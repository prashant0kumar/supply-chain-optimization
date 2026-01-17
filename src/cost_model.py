import numpy as np

def compute_cost_matrix(df, num_warehouses, num_customers):
    cost = np.zeros((num_warehouses, num_customers))
    for i in range(num_warehouses):
        for j in range(num_customers):
            cost[i][j] = (
                df.loc[i, "fuel_consumption_rate"] * 2 +
                df.loc[i, "traffic_congestion_level"] * 1.5 +
                df.loc[i, "delay_probability"] * 10
            )
    return cost
