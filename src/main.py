from data_loader import load_data
from cost_model import compute_cost_matrix
from optimization_model import optimize_supply_chain

DATA_PATH = "../data/dynamic_supply_chain_logistics_dataset.csv"

df = load_data(DATA_PATH)
df = df.sample(12, random_state=42).reset_index(drop=True)

warehouses = [f"W{i}" for i in range(3)]
customers = [f"C{j}" for j in range(4)]

supply = {warehouses[i]: int(df.loc[i, "warehouse_inventory_level"]) for i in range(3)}
demand = {c: 200 for c in customers}

cost_matrix = compute_cost_matrix(df, len(warehouses), len(customers))

model, x = optimize_supply_chain(warehouses, customers, supply, demand, cost_matrix)

with open("../results/output.txt", "w") as f:
    f.write(f"Status: {model.status}\n")
    f.write(f"Total Cost: {model.objective.value()}\n")
    for w in warehouses:
        for c in customers:
            if x[w][c].value() and x[w][c].value() > 0:
                f.write(f"{w} -> {c}: {x[w][c].value()} units\n")

print("PROJECT RUN SUCCESSFUL")
