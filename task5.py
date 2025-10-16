import numpy as np
from numpy import inf

d = np.array([[0, 10, 12, 11, 14],
              [10, 0, 13, 15, 8],
              [12, 13, 0, 9, 14],
              [11, 15, 9, 0, 16],
              [14, 8, 14, 16, 0]])

iteration = 100
n_ants = 5
n_citys = 5

m = n_ants
n = n_citys
e = 0.5
alpha = 1
beta = 2

visibility = 1 / d
visibility[visibility == inf] = 0
pheromone = 0.1 * np.ones((n, n))
rute = np.ones((m, n + 1), dtype=int)

for ite in range(iteration):
    rute[:, 0] = 1
    for i in range(m):
        temp_visibility = np.copy(visibility)
        for j in range(n - 1):
            cur_loc = int(rute[i, j] - 1)
            temp_visibility[:, cur_loc] = 0
            p_feature = np.power(pheromone[cur_loc, :], alpha)
            v_feature = np.power(temp_visibility[cur_loc, :], beta)
            combine_feature = np.multiply(p_feature, v_feature)
            total = np.sum(combine_feature)
            if total == 0:
                probs = np.ones(n) / n
            else:
                probs = combine_feature / total
            cum_prob = np.cumsum(probs)
            r = np.random.random_sample()
            city = np.nonzero(cum_prob >= r)[0][0] + 1
            rute[i, j + 1] = city
        left = list(set(range(1, n + 1)) - set(rute[i, :-1]))[0]
        rute[i, -1] = left

    dist_cost = np.zeros((m, 1))
    for i in range(m):
        s = 0
        for j in range(n):
            s += d[int(rute[i, j]) - 1, int(rute[i, (j + 1) % n]) - 1]
        dist_cost[i] = s

    dist_min_loc = np.argmin(dist_cost)
    dist_min_cost = dist_cost[dist_min_loc]
    best_route = rute[dist_min_loc, :]

    pheromone = (1 - e) * pheromone
    for i in range(m):
        for j in range(n):
            dt = 1 / dist_cost[i]
            a = int(rute[i, j]) - 1
            b = int(rute[i, (j + 1) % n]) - 1
            pheromone[a, b] += dt

print('Route of all the ants at the end:')
print(rute)
print()
print('Best path:', best_route)
print('Cost of the best path:', int(dist_min_cost[0]))
