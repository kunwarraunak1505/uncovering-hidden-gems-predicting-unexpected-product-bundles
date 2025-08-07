# Uncovering Hidden Gems: Predicting Unexpected Product Bundles

**Overview:**

This project utilizes market basket analysis to uncover surprisingly popular product combinations within a dataset of transactional data.  The goal is to identify unexpected product bundles that can inform targeted marketing campaigns and optimize inventory management.  The model aims to go beyond simply identifying frequently purchased items together, focusing instead on relationships that deviate from expected co-occurrence based on individual item popularity. This allows for the discovery of potentially lucrative, yet unforeseen, product pairings.

**How to Run:**

1. **Install Dependencies:**  Ensure you have Python 3 installed.  Then, install the necessary packages listed in `requirements.txt` using pip:

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Script:** Execute the main script using:

   ```bash
   python main.py
   ```

   The script expects a CSV file named `transactions.csv` in the same directory.  This file should contain transactional data with each row representing a transaction and columns representing the products purchased in that transaction (e.g., a comma-separated list of product IDs).  You can modify the `main.py` file to specify a different file path if needed.


**Example Output:**

The script will output a list of product bundles ranked by a surprise metric (e.g., lift ratio).  This metric quantifies how much more frequently two or more products are purchased together than would be expected based on their individual purchase probabilities.  The output will include the products in each bundle and their associated surprise score, allowing for easy identification of the most unexpected and potentially profitable combinations.  The output is written to a file named `unexpected_bundles.csv`.  Detailed information regarding the methodology and metrics used can be found within the code's comments and documentation.