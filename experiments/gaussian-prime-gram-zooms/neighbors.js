"use strict";

// Three noisy views of a Gram cloud. See NEIGHBORS.md for the design,
// references, tie conventions and limits of the comparisons.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const STARTS = [10001, 250001];
const SEEDS = [11, 31, 111, 311];
const DATABASE = 512, QUERIES = 128, K = 3;
const ids = n => Array.from({length: n}, (_, i) => i);
const increasing = (a, b) => a - b;
const union = lists => [...new Set(lists.flat())].sort(increasing);
const dist = (q, z) => (q[0] - z[0]) ** 2 + (q[1] - z[1]) ** 2;

function prime(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) if (n % d === 0) return false;
  return true;
}

function theta(t) {
  // Imaginary part of Stirling's log Gamma through the z^(-3) term.
  const x = 0.25, y = t / 2, r = x * x + y * y;
  return (x - 0.5) * Math.atan2(y, x) + 0.5 * y * Math.log(r) - y
    - y / (12 * r) - (y*y*y - 3*x*x*y) / (360*r*r*r) - t/2 * Math.log(Math.PI);
}

function cloud(start) {
  const points = [];
  for (let n = start; n < start + DATABASE + QUERIES; n++) {
    let t = 2 * Math.PI * (n + 0.125) / Math.log(n);
    for (let j = 0; j < 9; j++) {
      t -= (theta(t) - Math.PI*n) / (0.5 * Math.log(t / (2*Math.PI)));
    }
    let a = 0, b = 0;
    for (let p = 2; p <= Math.sqrt(t / (2*Math.PI)); p++) {
      if (!prime(p)) continue;
      const angle = t * Math.log(p);
      a += Math.cos(angle) / Math.sqrt(p);
      b += Math.sin(angle) / Math.sqrt(p);
    }
    points.push([a, b]);
  }
  return points;
}

function rng(seed) {
  return () => {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return (seed + 0.5) / 4294967296;
  };
}

function gaussian(rand) {
  return Math.sqrt(-2 * Math.log(rand())) * Math.cos(2 * Math.PI * rand());
}

function views(q, scale, rand, contaminated) {
  const v = ids(3).map(() => q.map(x => x + 0.04 * scale * gaussian(rand)));
  // Draw the same two uniforms even for the unshifted counterpart.
  const j = Math.floor(rand() * 3), angle = 2 * Math.PI * rand();
  if (contaminated) {
    v[j][0] += 0.35 * scale * Math.cos(angle);
    v[j][1] += 0.35 * scale * Math.sin(angle);
  }
  return v;
}

function orbit(a, b) {
  const points = new Set();
  for (const s of [-1, 1]) for (const t of [-1, 1]) {
    points.add([s*a, t*b].join(","));
    points.add([s*b, t*a].join(","));
  }
  return [...points].map(key => key.split(",").map(Number));
}

function gaussianPrime(a, b) {
  // (a,b) is the representative with 0 <= b <= a.
  return b ? prime(a*a + b*b) : prime(a) && a % 4 === 3;
}

function anchors(radius, mode, seed) {
  const selected = [], bins = new Map();
  for (let a = 0; a <= radius; a++) for (let b = 0; b <= a; b++) {
    const isPrime = gaussianPrime(a, b);
    if (mode === "prime") {
      if (isPrime) selected.push(...orbit(a, b));
      continue;
    }
    const points = orbit(a, b);
    const key = [Math.floor(Math.hypot(a, b)), points.length].join(",");
    if (!bins.has(key)) bins.set(key, []);
    bins.get(key).push({points, isPrime});
  }
  // Sample whole orbits without replacement, allowing prime overlap.
  const rand = rng(seed);
  for (const bin of bins.values()) {
    const count = bin.filter(item => item.isPrime).length;
    for (let i = bin.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [bin[i], bin[j]] = [bin[j], bin[i]];
    }
    for (let i = 0; i < count; i++) selected.push(...bin[i].points);
  }
  return selected;
}

function nearest(q, points) {
  let best = -1, distance = Infinity;
  for (let i = 0; i < points.length; i++) {
    const d = dist(q, points[i]);
    if (d < distance) {
      best = i;
      distance = d;
    }
  }
  return best;
}

function order(q, data, candidates) {
  return candidates.slice().sort((a, b) => dist(q, data[a]) - dist(q, data[b]) || a - b);
}

// Each ballot is a permutation of local IDs 0,...,m-1. The empty set
// has one order. Here m <= 9 so all integer counts are exact.
function dp(ballots, m) {
  assert(m >= 0 && m <= 3*K);
  const w = ids(m).map(() => Array(m).fill(0));
  for (const ballot of ballots) {
    for (let i = 0; i < m; i++) for (let j = i+1; j < m; j++) {
      w[ballot[i]][ballot[j]]++;
    }
  }
  const size = 1 << m;
  const cost = Array(size).fill(Infinity);
  const count = Array(size).fill(0);
  const last = Array(size).fill(-1);
  cost[0] = 0;
  count[0] = 1;
  for (let s = 1; s < size; s++) {
    for (let a = 0; a < m; a++) {
      if (!(s & (1 << a))) continue;
      // Put a last. Each vote preferring a to an earlier b disagrees.
      const rest = s ^ (1 << a);
      let value = cost[rest];
      for (let b = 0; b < m; b++) if (rest & (1 << b)) value += w[a][b];
      if (value < cost[s]) {
        cost[s] = value;
        last[s] = a;
        count[s] = count[rest];
      } else if (value === cost[s]) {
        count[s] += count[rest];  // keep smallest tied last ID
      }
    }
  }
  const rank = [];
  for (let s = size - 1; s; s ^= 1 << last[s]) rank.push(last[s]);
  return {rank: rank.reverse(), ties: count[size - 1], cost: cost[size - 1]};
}

function predict(v, data, buckets, grid) {
  // Every estimator sees the same shortlist, including the first-view baseline.
  const candidates = union(v.map(x => buckets[nearest(x, grid)]));
  const ranks = v.map(x => order(x, data, candidates));
  const shortlist = union(ranks.map(r => r.slice(0, K)));
  const ballots = ranks.map(r => r.filter(i => shortlist.includes(i)).map(i => shortlist.indexOf(i)));
  const solution = dp(ballots, shortlist.length);
  const mean = [0, 1].map(i => v.reduce((a, z) => a + z[i], 0) / 3);
  const median = [0, 1].map(i => v.map(z => z[i]).sort(increasing)[1]);
  const top = x => order(x, data, shortlist).slice(0, K);
  const predictions = {
    one: top(v[0]),
    mean: top(mean),
    median: top(median),
    kemeny: solution.rank.slice(0, K).map(i => shortlist[i]),
  };
  return {candidates, shortlist, predictions, ties: solution.ties};
}

const methods = ["one", "mean", "median", "kemeny", "oracle", "candidate"];
const emptyScores = () => Object.fromEntries(methods.map(name => [name, {hits: 0, all: 0, pairs: 0}]));

function run(start, scale, mode, seed, contaminated, points, grid) {
  const data = points.slice(0, DATABASE), queries = points.slice(DATABASE);
  const buckets = grid.map(() => []);
  const all = ids(data.length);
  for (const i of all) buckets[nearest(data[i], grid)].push(i);
  const rand = rng(seed + 201);
  const ans = emptyScores();
  let work = 0, short = 0, nonempty = 0, unique = 0;
  for (const q of queries) {
    const noisy = views(q, scale, rand, contaminated);
    const {candidates, shortlist, predictions, ties} = predict(noisy, data, buckets, grid);
    work += candidates.length;
    short += shortlist.length;
    if (shortlist.length) {
      nonempty++;
      if (ties === 1) unique++;
    }
    // The clean query is used only for truth and oracle comparisons here.
    const truth = order(q, data, all).slice(0, K);
    predictions.oracle = order(q, data, shortlist).slice(0, K);
    predictions.candidate = order(q, data, candidates).slice(0, K);
    for (const name of methods) {
      const h = predictions[name].filter(x => truth.includes(x)).length;
      ans[name].hits += h;
      ans[name].all += Number(h === K);
      ans[name].pairs += h * (h - 1) / 2;
    }
  }
  return {start, scale, mode, seed, contaminated, N: queries.length, work, short, nonempty, unique, ans};
}

function summarize(results) {
  const groups = {};
  for (const row of results) {
    const key = [row.scale, row.mode, row.contaminated].join(",");
    const g = groups[key] ??= {N: 0, work: 0, short: 0, nonempty: 0, unique: 0, ans: emptyScores()};
    for (const field of ["N", "work", "short", "nonempty", "unique"]) g[field] += row[field];
    for (const name of methods) {
      for (const f of ["hits", "all", "pairs"]) g.ans[name][f] += row.ans[name][f];
    }
  }
  for (const g of Object.values(groups)) {
    g.work /= g.N;
    g.short /= g.N;
    g.unique /= g.nonempty;
    for (const z of Object.values(g.ans)) {
      z.hits /= K * g.N;
      z.all /= g.N;
      z.pairs /= (K * (K - 1) / 2) * g.N;
    }
  }
  return groups;
}

// Count individual grid points in each shell and orbit-size stratum.
function histogram(grid) {
  const counts = {};
  assert.equal(new Set(grid.map(p => p.join(","))).size, grid.length);
  for (const [a, b] of grid) {
    const size = a === 0 && b === 0 ? 1 : a*b === 0 || Math.abs(a) === Math.abs(b) ? 4 : 8;
    const key = [Math.floor(Math.hypot(a, b)), size].join(",");
    counts[key] = (counts[key] || 0) + 1;
  }
  return counts;
}

function experiment() {
  const selfTests = selfTest();
  const conditions = [];
  for (const start of STARTS) {
    const raw = cloud(start);
    for (const scale of [4, 8]) {
      const points = raw.map(z => z.map(x => x * scale));
      const radius = Math.ceil(Math.max(...points.flat().map(Math.abs))) + Math.ceil(scale * 0.5) + 4;
      const primes = anchors(radius, "prime", 0);
      const target = histogram(primes);
      for (const seed of SEEDS) {
        const matched = anchors(radius, "matched", seed + 23401);
        assert.deepEqual(histogram(matched), target);
        for (const [mode, grid] of [["prime", primes], ["matched", matched]]) {
          for (const contaminated of [false, true]) {
            conditions.push(run(start, scale, mode, seed, contaminated, points, grid));
          }
        }
      }
    }
  }
  return {selfTests, conditions, summary: summarize(conditions)};
}

function permutations(a) {
  if (!a.length) return [[]];
  return a.flatMap((x, i) => permutations(a.slice(0, i).concat(a.slice(i+1))).map(r => [x, ...r]));
}

function selfTest() {
  assert.deepEqual(dp([[], [], []], 0), {rank: [], ties: 1, cost: 0});
  assert.deepEqual(dp([[0,1,2], [1,2,0], [2,0,1]], 3), {rank: [1,2,0], ties: 3, cost: 4});
  assert.deepEqual(dp([ids(9), ids(9), ids(9)], 9), {rank: ids(9), ties: 1, cost: 0});
  assert(gaussianPrime(1,1) && gaussianPrime(2,1) && gaussianPrime(3,0));
  assert(!gaussianPrime(0,0) && !gaussianPrime(1,0) && !gaussianPrime(5,0) && !gaussianPrime(3,3));
  assert.deepEqual(order([0,0], [[1,0], [-1,0]], [1,0]), [0,1]);
  let fixtures = 0;
  for (let m = 1; m <= 5; m++) {
    const ps = permutations(ids(m));
    for (let k = 0; k < 30; k++) {
      const ballots = [ps[k % ps.length], ps[(k*11+3) % ps.length], ps[(k*17+5) % ps.length]];
      const scores = ps.map(r => {
        let total = 0;
        for (const b of ballots) for (let i = 0; i < m; i++) for (let j = i+1; j < m; j++) {
          total += Number(b.indexOf(r[i]) > b.indexOf(r[j]));
        }
        return total;
      });
      const cost = Math.min(...scores);
      const winners = ps.filter((_, i) => scores[i] === cost);
      winners.sort((a, b) => {
        for (let i = m - 1; i >= 0; i--) if (a[i] !== b[i]) return a[i] - b[i];
        return 0;
      });
      assert.deepEqual(dp(ballots, m), {rank: winners[0], cost, ties: winners.length});
      fixtures++;
    }
  }
  return fixtures;
}

if (require.main === module) {
  if (process.argv.includes("--test")) {
    console.log(JSON.stringify({selfTests: selfTest()}));
  } else if (process.argv.includes("--check")) {
    const file = path.join(__dirname, "neighbors_results.json");
    const actual = experiment();
    assert.deepEqual(actual, JSON.parse(fs.readFileSync(file, "utf8")));
    console.log("All 64 condition records and 8 summaries match.");
  } else {
    console.log(JSON.stringify(experiment(), null, 2));
  }
}
