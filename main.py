"""
Manufacturing Cost and Profitability Analysis

Calculates material, wastage, labour, and machine costs; determines
selling revenue, profit, profit margin, and whether the target margin
has been achieved.
"""


def get_positive_float(prompt, allow_zero=False):
    """Read a valid non-negative (or positive) number from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (not allow_zero and value == 0):
                print("Enter a {} number.".format(
                    "non-negative" if allow_zero else "positive"
                ))
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def calculate_manufacturing_cost(
    quantity,
    material_per_unit,
    material_rate,
    wastage_percent,
    labour_per_unit,
    machine_hours,
    machine_rate,
    selling_price_per_unit,
):
    """Return a dictionary containing all manufacturing calculations."""
    material_cost = quantity * material_per_unit * material_rate
    wastage_cost = material_cost * wastage_percent / 100
    labour_cost = quantity * labour_per_unit
    machine_cost = machine_hours * machine_rate

    total_cost = material_cost + wastage_cost + labour_cost + machine_cost
    total_revenue = quantity * selling_price_per_unit
    profit = total_revenue - total_cost

    cost_per_unit = total_cost / quantity
    profit_margin = (profit / total_revenue) * 100 if total_revenue else 0

    return {
        "material_cost": material_cost,
        "wastage_cost": wastage_cost,
        "labour_cost": labour_cost,
        "machine_cost": machine_cost,
        "total_cost": total_cost,
        "total_revenue": total_revenue,
        "profit": profit,
        "cost_per_unit": cost_per_unit,
        "profit_margin": profit_margin,
    }


def main():
    print("=" * 55)
    print(" MANUFACTURING COST AND PROFITABILITY ANALYSIS")
    print("=" * 55)

    while True:
        try:
            quantity = int(input("Enter number of units produced: "))
            if quantity <= 0:
                print("Production quantity must be a positive whole number.")
            else:
                break
        except ValueError:
            print("Enter a valid whole number.")
    material_per_unit = get_positive_float(
        "Enter material required per unit: ", allow_zero=True
    )
    material_rate = get_positive_float(
        "Enter material cost per unit of material (Rs.): ", allow_zero=True
    )
    wastage_percent = get_positive_float(
        "Enter wastage percentage: ", allow_zero=True
    )
    labour_per_unit = get_positive_float(
        "Enter labour charge per finished unit (Rs.): ", allow_zero=True
    )
    machine_hours = get_positive_float(
        "Enter total machine hours: ", allow_zero=True
    )
    machine_rate = get_positive_float(
        "Enter machine cost per hour (Rs.): ", allow_zero=True
    )
    selling_price = get_positive_float(
        "Enter selling price per finished unit (Rs.): ", allow_zero=True
    )
    target_margin = get_positive_float(
