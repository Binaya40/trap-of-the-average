# Two Lines, One Number: The Trap of the Average in Development Policy

This repository contains the simulated dataset and Python code used to illustrate the concept of **Heterogeneous Treatment Effects** through the stories of two sisters in a Nepali village: *Mina* (a subsistence farmer) and *Sarita* (a tea shop owner).

---
## Purpose of the Repository

This repository demonstrates how the **Average Treatment Effect (ATE)** can mask starkly different human realities. In this simulation, a $500 grant is distributed to entrepreneurs:

- The **Average View:** Shows a modest, positive return on investment across the board.
- The **Reality:** The grant acts as a catalyst for growth for some (*Sarita*), while providing vital debt relief and stability for others (*Mina*). 

This resource is designed for:

- Teaching and classroom demonstrations.
- Illustrations for blog posts or academic presentations on development economics.

---

## Repository Contents:

### **1. [`heterogeneity_data.csv`](heterogeneity_data.csv)**

A fully simulated dataset representing a hypothetical $500 grant distribution.

- **id:** Unique identifier
- **x1:** Entrepreneur type (1 = Farmer, 0 = Shopkeeper)
- **x2:** Years in current activity
- **x3:** Electricity access (1= Yes, 0 = No)
- **x4:** Gender (1 = Female, 0 = Male)
- **x5:** Number of dependents 
- **t:** Treatment assignment (1 = Received $500 grant, 0 = Control)
- **y0:** Monthly business income ($) 6 months before the treatment
- **y1:** Monthly business income ($) 6 months after the treatment
- **y2:** Absolute ($) income change
- **y3:** Percentage income change 

**NOTE:** This dataset is **synthetic**. It is intended for educational purposes only and is not suitable for empirical research. See `DATA_LICENSE.txt` for license and disclaimer.


