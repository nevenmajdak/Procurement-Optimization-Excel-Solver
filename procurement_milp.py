import math
from scipy.optimize import milp, LinearConstraint, Bounds

P = ["OL", "PP", "SP", "EL"]
S = ["A", "B", "C", "D"]
demand = [15000, 8000, 5000, 4100]
feed_ratio = [1.2, 1.1, 1.3, 1.4]
box_ratio = [0.10, 0.15, 0.12, 0.20]
feed_price = [0.80, 0.85, 0.78, 0.75]
feed_cap = [15000, 12000, 15000, 10000]
pack_price = [50, 55, 47, 60]
pack_cap = [20, 20, 15, 30]

req = [demand[i] * feed_ratio[i] for i in range(4)]
boxes = sum(math.ceil(round(demand[i] * box_ratio[i], 6)) for i in range(4))
stock_used = min(1200, sum(req))
left = sum(req) - stock_used

# positions of the variables in the solution vector
use = [[4 * s + i for i in range(4)] for s in range(4)]
old = [16, 17, 18, 19]
buy = [20, 21, 22, 23]
trucks, use_d, use_c = 24, 25, 26
packs = [27, 28, 29, 30]
n = 31

A, low, high = [], [], []
def add(terms, lo, hi):
    row = [0] * n
    for var, coef in terms:
        row[var] += coef
    A.append(row)
    low.append(lo)
    high.append(hi)

inf = math.inf
for i in range(4):
    add([(use[s][i], 1) for s in range(4)] + [(old[i], 1)], req[i], req[i])
add([(v, 1) for v in old], stock_used, stock_used)
for s in range(4):
    add([(use[s][i], 1) for i in range(4)] + [(buy[s], -1)], -inf, 0)
    add([(buy[s], 1)], 0, feed_cap[s])
    add([(packs[s], 1)], 0, pack_cap[s])
add([(buy[2], 1), (trucks, -5000)], 0, 0)
add([(buy[3], 1), (use_d, -feed_cap[3])], -inf, 0)
add([(buy[3], 1), (use_d, -6000)], 0, inf)
add([(packs[2], 1), (use_c, -pack_cap[2])], -inf, 0)
add([(packs[2], 1), (use_c, -10)], 0, inf)
add([(use[1][1], 1)], 0.4 * req[1], inf)
add([(use[2][3], 1)], 0.5 * req[3], inf)
add([(packs[1], 1)] + [(v, -0.3) for v in packs], 0, inf)
add([(v, 0.95) for v in buy], 0.95 * left + 1000, inf)
add([(v, 100) for v in packs], boxes - 30 + 50, inf)

# disposal plus storage cost for each kg of leftover feed
k = 0.05 * 0.10 + 0.95 * 0.02
cost = [0] * n
for s in range(4):
    cost[buy[s]] = feed_price[s] + k
    cost[packs[s]] = pack_price[s] + 0.01 * 100
cost[use_d] = 400
const = -k * left + 0.01 * (30 - boxes)

integrality = [0] * 24 + [1] * 7
upper = [inf] * n
upper[use_d] = upper[use_c] = 1
res = milp(cost, constraints=LinearConstraint(A, low, high), bounds=Bounds(0, upper), integrality=integrality, options={"mip_rel_gap": 0})
if not res.success:
    raise SystemExit(res.message)

x = res.x
print(f"Total cost: EUR {res.fun + const:,.2f}")
for s in range(4):
    split = ", ".join(f"{P[i]} {x[use[s][i]]:,.1f}" for i in range(4))
    print(f"FeedSup{S[s]}: bought {x[buy[s]]:,.1f} kg ({split})")
for s in range(4):
    print(f"PackSup{S[s]}: {round(x[packs[s]])} packs")
