# D.D Variasi — Business Intelligence Dashboard

A Streamlit analytics workspace for sales performance, demand patterns, forecasting, model evaluation, and business decision support.

## Dashboard modules
1. Business Overview
2. Sales Performance
3. Demand Patterns
4. Forecast Analytics
5. Model Evaluation
6. Business Insights

## Run locally (Windows)
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Data sources
- `data/sales_transactions.csv`: transaction-level aggregate sales input.
- `data/product_master.csv`: product and category reference.
- `data/output_eda/`: prepared analytical summaries.
- `data/output_model/`: forecast outputs and model evaluation results.

## Connect business data
The dashboard supports session-based CSV uploads from the sidebar. Uploaded files replace the corresponding source for the active session only; bundled files are not overwritten.

Required columns:
- Sales: `date`, `sales_group`, `quantity_sold`
- Product master: `base_product`, `category` (product identifiers and names can also be included)
- Daily forecast: `date`, `sales_group`, `forecast_qty`

Use consistent product identifiers across transaction, product master, and forecast files. For SKU-level analysis, provide SKU-level transaction records and a matching product master. To enable financial and inventory analysis, include selling price, purchase price, supplier lead time, and current stock data in the appropriate source tables.

## Notes
- Forecast Analytics visualizes forecast outputs supplied as a CSV; it does not retrain a forecasting model.
- Model Evaluation reads the model comparison and fold-evaluation files in `data/output_model/`.
- Uploads are session-scoped and do not persist after the active dashboard session ends.
