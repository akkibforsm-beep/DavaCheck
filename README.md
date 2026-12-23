# 💊 DavaCheck - Save Money on Medicines

**Built with Codex | GFG Build with Codex Challenge**

DavaCheck helps Indian families compare Brand medicine price vs Generic medicine price and save money. It also checks medicine expiry and lets users report fake medicines.

> ⚠️ Disclaimer: This app uses sample data for demo purpose only. This is NOT medical advice. Always consult your doctor / pharmacist before taking any medicine.

### 🔍 Features

1. **Medicine Price Search:** Search any medicine like Crocin, Dolo, Azithral - See Brand Price, Generic Price, You Save Amount & %
2. **Category Filter:** Filter by Fever, Antibiotic, Acidity, Allergy, Pain, Vitamin
3. **Expiry Checker:** Enter expiry date - Get Safe / Expiring Soon / Expired status
4. **Fake Medicine Report:** Report fake medicine with Shop Name & City - Saved in `reports.csv`
5. **Top 5 Money Savers:** Homepage shows medicines where you save the most

### 🛠️ Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **AI Assistant:** OpenAI Codex (Codex Plus)
- **Data:** CSV (`medicines.csv`)
- **Deployment:** Streamlit Cloud

### 🚀 How to Run Locally

```bash
git clone https://github.com/YOUR-USERNAME/DavaCheck.git
cd DavaCheck
pip install -r requirements.txt
streamlit run app.py
```
