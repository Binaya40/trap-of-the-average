# Two Lines, One Number: The Trap of the Average in Development Policy

This repository contains the simulated dataset and Python code used to illustrate the concept of **Heterogeneous Treatment Effects** through the stories of two sisters in a Nepali village: *Mina* (a subsistence farmer) and *Sarita* (a tea shop owner).

---
## Purpose of the Repository

This repository demonstrates how the **Average Treatment Effect (ATE)** can mask starkly different human realities. In this simulation, a $1,000 investment grant is distributed to entrepreneurs:

- The **Average View:** Shows a modest, positive return on investment across the board.
- The **Reality:** The grant acts as a catalyst for growth for some (*Sarita*), while providing vital debt relief and stability for others (*Mina*). 

This resource is designed for:

- Teaching and classroom demonstrations.
- Illustrations for blog posts or academic presentations on development economics.

---

## Repository Contents:

### **1. [`heterogeneity_data.csv`](heterogeneity_data.csv)**

A fully simulated dataset representing a hypothetical $1,000 one time invesment grant distribution.

- **id:** Unique identifier
- **x1:** Entrepreneur type (1 = Farmer, 0 = Shopkeeper)
- **x2:** Years in current activity
- **x3:** Electricity access (1= Yes, 0 = No)
- **x4:** Gender (1 = Female, 0 = Male)
- **x5:** Number of dependents 
- **t:** Treatment assignment (1 = Received $1,000 grant, 0 = Control)
- **y0:** Monthly business income ($) 6 months before the treatment
- **y1:** Monthly business income ($) 6 months after the treatment
- **y2:** Absolute ($) income change
- **y3:** Percentage income change 

**NOTE:** This dataset is **synthetic**. It is intended for educational purposes only and is not suitable for empirical research. See [`DATA_LICENSE.txt`](DATA_LICENSE.txt) for license and disclaimer.

### **2. [`code/hetero_simulation.py`](code/hetero_simulation.py)**

Code to generate the simulated dataset. The simulation encodes:
- Random treatment assignment, no targeting, no compliance issue and no spillover.
- The average treatment effect exists but is modest and misleading. Control group’s outcomes evolve naturally with noise. Small growth or stagnation depending on type. 
- Heterogeneous effects are stark and narratively clear. Treatment does not increase mean outcomes much (minimal mean effect) for farmers whereas direct multiplicative effect for shopkeepers. 

### **3. [`code/visualisation.py`](code/visualisation.py)**

Python script creating visualisations: 
- Bar diagram showing the overall treatment effect and effect by entrepreneur type (farmer vs shopkeeper). 
- Density plot showing income for farmers and shopkeeper. 
- Slop chart depicting the rate of change of income
- Box plot illustrating heterogeneity through percentage change in income. 

### **4. [`supplementary_file.pdf`](supplementary_file.pdf)**

The file contains results for:
- Covariate balance check (using t-test and Standarised Mean Difference)
- Average Treatment Effect and Heterogeneity Analysis 
- Test of Heterogeneity
The results are not included in the blog post. The results are for realism and educational reuse. 

### **5. [`DATA_LICENSE.txt`](DATA_LICENSE.txt)**
The dataset is released under **CC BY-NC 4.0** and includes a full disclaimer stating that the data is simulated and unsuitable for empirical research.

### **6. [`LICENSE`](LICENSE)**
MIT License for code. You may reuse or modify the **code** for any purpose.

---
## Getting Started 

### Requirements 
This project requires **Python 3.10 ** or later and the following libraries:
- `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy.stats`

### Quick Start
1. download or clone this repository
2. Ensure the dataset [`heterogeneity_data.csv`](heterogeneity_data.csv) is in the same folder as the scripts.
3. Run [`code/visualisation.py`](code/visualisation.py) to reproduce the blog's figures:

---
## Important Disclaimer

The dataset in this repository is **fictional** and generated solely for demonstration.  
It must **NOT** be used for research, publication, evaluation, or policy analysis.

---
## About the Project
This project is part of the blog series **The Human Architecture of Development**, which explores how economic imagination and mechanism design can create more flexible, human-centric policies.

**Read the full story here:** https://binayachalise.com.np/season-2

---
## Learn More
The Myths of the Average Person: One Number, Two Economic Lives. https://binayachalise.com.np/260125-p1 

---
## Citation
If you use this repository in your teaching or presentations, please cite:

Chalise, B. (2026). *Two Lines, One Number: The Trap of the Average in Development Policy*. GitHub Repository. Available at: https://github.com/Binaya40/trap-of-the-average 

---
## Contact
Feel free to open an **Issue** if you find bugs in the code or contact the author. 

