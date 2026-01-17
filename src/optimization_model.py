import pulp

def optimize_supply_chain(warehouses, customers, supply, demand, cost_matrix):
    model = pulp.LpProblem("SupplyChainOptimization", pulp.LpMinimize)

    x = pulp.LpVariable.dicts("Ship", (warehouses, customers), lowBound=0)

    model += pulp.lpSum(
        cost_matrix[i][j] * x[warehouses[i]][customers[j]]
        for i in range(len(warehouses))
        for j in range(len(customers))
    )

    for w in warehouses:
        model += pulp.lpSum(x[w][c] for c in customers) <= supply[w]

    for c in customers:
        model += pulp.lpSum(x[w][c] for w in warehouses) == demand[c]

    model.solve()
    return model, x
