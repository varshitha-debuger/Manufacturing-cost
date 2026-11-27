# Manufacturing-cost
Manufacturing Cost and Profitability Analysis
1. Problem Statement
Develop a Python program to calculate the manufacturing cost of a production
batch by considering material costs, labour charges, material wastage, and
machine costs. The program calculates the selling revenue, total profit or
loss, and profit margin. It then checks whether the actual profit margin
meets a specified target.
2. Objectives
- Calculate the total material cost for the production quantity.
- Calculate additional material cost caused by wastage.
- Calculate labour and machine operating costs.
- Determine total production cost and cost per unit.
- Calculate sales revenue, profit or loss, and profit margin.
- Compare the actual profit margin with the target margin.
3. Assumptions
1. Production quantity is a positive whole number.
2. Material requirement and labour charge are specified per finished unit.
3. Material rate is the cost per unit of material.
4. Wastage is calculated as a percentage of the basic material cost.
5. Machine cost is calculated from total machine hours multiplied by the
   machine rate per hour.
6. All amounts are in Indian rupees (Rs.).
7. Profit margin is calculated as (Profit / Sales Revenue) * 100.
8. The target is a profit-margin percentage, not a fixed rupee amount.
9. Taxes, packaging, transport, depreciation, and other overheads are not
   included unless added as separate cost components.
4. Algorithm
1. Start the program.
2. Read and validate production quantity.
3. Read material required per unit and material rate.
4. Read wastage percentage.
5. Read labour charge per unit.
6. Read total machine hours and machine rate per hour.
7. Read selling price per unit and target profit margin.
8. Calculate material cost:
   Material Cost = Quantity * Material Required Per Unit * Material Rate
9. Calculate wastage cost:
   Wastage Cost = Material Cost * Wastage Percentage / 100
10. Calculate labour cost:
    Labour Cost = Quantity * Labour Charge Per Unit
11. Calculate machine cost:
    Machine Cost = Machine Hours * Machine Rate
12. Calculate total production cost by adding all four costs.
13. Calculate total revenue:
    Revenue = Quantity * Selling Price Per Unit
14. Calculate profit:
    Profit = Revenue - Total Production Cost
15. Calculate profit margin:
    Profit Margin = (Profit / Revenue) * 100
16. If profit is negative, report a loss. Otherwise compare the actual margin
    with the target margin and report whether the target is achieved.
17. Display the cost summary and result.
18. Stop.
5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input production quantity/]
    B --> C[/Input material, wastage, labour and machine details/]
    C --> D[/Input selling price and target margin/]
    D --> E[Calculate material and wastage costs]
    E --> F[Calculate labour and machine costs]
    F --> G[Calculate total cost and sales revenue]
    G --> H[Calculate profit and profit margin]
    H --> I{Is profit negative?}
    I -- Yes --> J[Display loss]
    I -- No --> K{Is actual margin >= target?}
    K -- Yes --> L[Display target achieved]
    K -- No --> M[Display target not achieved]
    J --> N[/Display cost summary/]
    L --> N
    M --> N
    N --> O([Stop])
```
6. Pseudocode
BEGIN
    INPUT quantity
    INPUT material_per_unit, material_rate
    INPUT wastage_percent
    INPUT labour_per_unit
    INPUT machine_hours, machine_rate
    INPUT selling_price_per_unit
    INPUT target_margin

    material_cost = quantity * material_per_unit * material_rate
    wastage_cost = material_cost * wastage_percent / 100
    labour_cost = quantity * labour_per_unit
    machine_cost = machine_hours * machine_rate

    total_cost = material_cost + wastage_cost
                 + labour_cost + machine_cost
    revenue = quantity * selling_price_per_unit
    profit = revenue - total_cost
    cost_per_unit = total_cost / quantity
    profit_margin = (profit / revenue) * 100

    IF profit < 0 THEN
        DISPLAY "LOSS"
    ELSE IF profit_margin >= target_margin THEN
        DISPLAY "TARGET ACHIEVED"
    ELSE
        DISPLAY "TARGET NOT ACHIEVED"
    END IF

    DISPLAY all costs, revenue, profit and margin
END
7. Python Source Code
The complete program is available in [manufacturing_cost.py](manufacturing_cost.py).

Run it with:
python manufacturing_cost.py
The program uses basic Python concepts: variables, input/output, arithmetic
operators, functions, dictionaries, conditional statements, loops, and
exception handling.
8. Sample Test Cases
Test	Quantity	Material/unit	Material rate	Wastage %	Labour/unit	Machine hours	Machine rate	Selling price/unit	Target margin
1	100	2	50	5	20	10	100	100	20
2	50	1	100	10	30	5	200	150	15
3	100	1	50	0	10	5	100	100	20


Expected results
Test	Material cost	Wastage cost	Labour cost	Machine cost	Total cost	Revenue	Profit/(Loss)	Margin	Decision
1	Rs. 10,000	Rs. 500	Rs. 2,000	Rs. 1,000	Rs. 13,500	Rs. 10,000	-Rs. 3,500	-35.00%	Loss
2	Rs. 5,000	Rs. 500	Rs. 1,500	Rs. 1,000	Rs. 8,000	Rs. 7,500	-Rs. 500	-6.67%	Loss
3	Rs. 5,000	Rs. 0	Rs. 1,000	Rs. 500	Rs. 6,500	Rs. 10,000	Rs. 3,500	35.00%	Target achieved


9. Sample Input and Output
Sample input (Test 3):
Enter number of units produced: 100
Enter material required per unit: 1
Enter material cost per unit of material (Rs.): 50
Enter wastage percentage: 0
Enter labour charge per finished unit (Rs.): 10
Enter total machine hours: 5
Enter machine cost per hour (Rs.): 100
Enter selling price per finished unit (Rs.): 100
Enter target profit margin percentage: 20
Expected output (rounded to 2 decimal places):
--------------- COST SUMMARY ----------------
Material cost       : Rs. 5000.00
Wastage cost        : Rs. 0.00
Labour charges      : Rs. 1000.00
Machine cost        : Rs. 500.00
----------------------------------------------
Total production cost: Rs. 6500.00
Cost per unit        : Rs. 65.00
Total sales revenue  : Rs. 10000.00
Profit / Loss        : Rs. 3500.00
Profit margin        : 35.00%

------------- PROFIT TARGET CHECK ------------
Result: TARGET ACHIEVED.
Actual margin (35.00%) meets or exceeds target (20.00%).
10. Conclusion
The Manufacturing Cost and Profitability Analysis program calculates the
major production costs, total cost, revenue, profit or loss, and profit
margin. By comparing the actual margin with the specified target, it helps
identify whether a production batch satisfies the required profitability
level. The program also validates user input to reduce invalid calculations.
