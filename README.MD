# ProductionCo Monthly Procurement Optimization (MILP — Excel Solver & Python)

A Mixed-Integer Linear Programming (MILP) solution designed to minimize monthly raw material (feed) and packaging procurement costs for a manufacturing operation across four product lines (**OL**, **PP**, **SP**, **EL**) and eight suppliers.

The model is implemented and cross-verified in two environments:
1. **Microsoft Excel (Solver — Simplex LP):** Interactive workbook for business users and scenario testing (`ProductionCo_Procurement_MILP.xlsx`).
2. **Python (`scipy.optimize.milp`):** Reproducible programmatic solver for automation and scalability (`procurement_milp.py`).

---

## Business Problem & Input Parameters

ProductionCo must purchase feed and packaging boxes for one month of production at the lowest possible total cost while meeting demand, inventory, and sourcing rules:

### 1. Product Demand & Recipes

| Product | Demand (kg) | Feed (kg/kg) | Boxes (pcs/kg) | Total Feed (kg) | Total Boxes |
|---|---:|---:|---:|---:|---:|
| **OL** | 15,000 | 1.20 | 0.10 | 18,000 | 1,500 |
| **PP** | 8,000 | 1.10 | 0.15 | 8,800 | 1,200 |
| **SP** | 5,000 | 1.30 | 0.12 | 6,500 | 600 |
| **EL** | 4,100 | 1.40 | 0.20 | 5,740 | 820 |
| **Total** | **32,100** | — | — | **39,040** | **4,120** |

### 2. Feed Suppliers

| Feed Supplier | Price (EUR/kg) | Max Capacity (kg) | Order Condition |
|---|---:|---:|---|
| **FeedSupA** | 0.80 | 15,000 | None |
| **FeedSupB** | 0.85 | 12,000 | None |
| **FeedSupC** | 0.78 | 15,000 | Full 5,000 kg trucks only |
| **FeedSupD** | 0.75 | 10,000 | Min. 6,000 kg and EUR 400 delivery fee, if used |

### 3. Packaging Suppliers

| Box Supplier | Price (EUR / pack of 100) | Max Capacity (packs) | Order Condition |
|---|---:|---:|---|
| **PackSupA** | 50.00 | 20 | None |
| **PackSupB** | 55.00 | 20 | None |
| **PackSupC** | 47.00 | 15 | Min. 10 packs, if used |
| **PackSupD** | 60.00 | 30 | None |

### 4. Inventory, Spoilage & Sourcing Rules
* **Opening & Ending Stock:** Opening stock (1,200 kg feed, 30 boxes) is consumed first; minimum ending stock requires at least 1,000 kg of usable feed and 50 boxes.
* **Spoilage & Storage Costs:** 5% of leftover feed spoils (disposal costs EUR 0.10/kg), while usable ending inventory incurs storage fees of EUR 0.02/kg for feed and EUR 0.01/box.
* **Quality & Sourcing Mandates:** At least 40% of PP feed must come from Supplier B, at least 50% of EL feed from Supplier C, and at least 30% of purchased boxes from Supplier B.

---

## Key Results & Sensitivity Analysis

Both the Excel Solver model and the Python `SciPy` script converge to the exact same global optimum:

* **Minimum Total Monthly Cost:** **EUR 33,036.47**
  * **Feed purchases:** EUR 30,490.11 (38,892.63 kg purchased; 1,052.63 kg leftover; 52.63 kg spoiled)
  * **Packaging purchases:** EUR 2,120.00 (42 packs / 4,200 boxes ordered; 110 ending boxes)
  * **Delivery, disposal & storage fees:** EUR 426.36 (EUR 400.00 delivery + EUR 5.26 disposal + EUR 21.10 storage)

### Financial Impact of Business Rules (Sensitivity Analysis)
Each business rule was toggled off individually to quantify its exact monthly cost impact:

| Rule Removed | Monthly Cost of the Rule (EUR) |
|---|---:|
| Minimum ending stock | **918.37** |
| FeedSupD delivery fee | **400.00** |
| PP feed: minimum share from B (40%) | **176.00** |
| Boxes: minimum share from B (30%) | **30.00** |
| FeedSupC full trucks only | 0.00 |
| FeedSupD minimum order | 0.00 |
| PackSupC minimum order | 0.00 |
| EL feed: minimum share from C (50%) | 0.00 |

*(Note: Rule costs are measured one at a time and are non-additive.)*

---

## Model & Results Preview

### 1. Executive Summary & Cost Breakdown
![Summary](images/01_Summary.png)

### 2. Business Rule Sensitivity Analysis
![Scenarios](images/04_Scenarios.png)

### 3. Inputs, Parameters & Rule Switches
![Inputs](images/02_Inputs.png)

### 4. Excel Solver Configuration & Python Verification
![Solver Parameters](images/03_Solver.png)

![Python SciPy Output](images/05_Python_Results.png)

---

## Repository Structure

```text
├── ProductionCo_Procurement_MILP.xlsx   # Interactive Excel workbook (Summary, Inputs, Model, Scenarios)
├── procurement_milp.py                  # Standalone Python MILP script using SciPy
├── images/
│   ├── 01_Summary.png                   # Excel Summary - Optimal monthly procurement plan & cost breakdown
│   ├── 02_Inputs.png                    # Excel Inputs - Demand, supplier rates, parameters & rule switches
│   ├── 03_Solver.png                    # Excel Solver - Simplex LP objective, decision variables & constraints
│   ├── 04_Scenarios.png                 # Excel Scenarios - Sensitivity analysis & monthly cost per business rule
│   └── 05_Python_Results.png            # Python SciPy - Console output verifying exact optimal solution
└── README.md                            # Project documentation and results
```

---

## How to Reproduce

### Option A: Excel Solver
1. Open `ProductionCo_Procurement_MILP.xlsx`.
2. Modify any editable parameters or toggle rule switches (`1` = On, `0` = Off) on the `Inputs` sheet.
3. Navigate to **Data → Solver → Solve** (configured with Simplex LP and 0% integer optimality tolerance).

### Option B: Python (`SciPy`)
1. Ensure Python 3.9+ and `scipy` are installed (`pip install scipy`).
2. Run the optimization script:
   ```bash
   python procurement_milp.py
   ```
3. The console outputs the verified minimum cost (`EUR 33,036.47`), optimal supplier allocations per product, and box pack orders.

*Disclaimer: All company names, prices, and operational figures are fictional and created for analytical portfolio demonstration.*
