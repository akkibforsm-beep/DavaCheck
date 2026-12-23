import csv
import os
from datetime import date, timedelta

import streamlit as st
try:
    import plotly.graph_objects as go
    PLOTLY_AVAILABLE = True
except ModuleNotFoundError:
    go = None
    PLOTLY_AVAILABLE = False


st.set_page_config(page_title="DavaCheck", page_icon="💊", layout="wide")

DATA_FILE = "medicines.csv"
REPORT_FILE = "reports.csv"


def clean_name(value):
    return str(value).strip().lower().replace("_", " ").replace("-", " ")


def find_column(headers, names, default=None):
    columns = {clean_name(c): c for c in headers}
    for name in names:
        if clean_name(name) in columns:
            return columns[clean_name(name)]
    for column in headers:
        key = clean_name(column)
        if any(clean_name(name) in key or key in clean_name(name) for name in names):
            return column
    return default


@st.cache_data
def load_medicines():
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame()
    try:
        with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader), reader.fieldnames or []
    except Exception as exc:
        st.error(f"medicines.csv read nahi ho paayi: {exc}")
        return [], []


def money(value):
    try:
        return f"₹{float(value):,.2f}"
    except (TypeError, ValueError):
        return "—"


def to_number(value):
    try:
        text = str(value or "").replace("₹", "").replace(",", "").strip()
        return float(text) if text else None
    except (TypeError, ValueError):
        return None


def get_columns(headers):
    return {
        "name": find_column(headers, ["medicine name", "medicine", "brand name", "brand", "name"]),
        "brand_price": find_column(headers, ["brand price", "branded price", "mrp", "price"]),
        "generic_price": find_column(headers, ["generic price", "generic medicine price"]),
        "category": find_column(headers, ["category", "type", "medicine category"]),
        "use_for": find_column(headers, ["use for", "uses", "use", "indication", "description"]),
    }


def show_medicine(item, cols):
    row = item["row"]
    brand_price = item["brand"]
    generic_price = item["generic"]
    save = None
    save = item["saving"] if generic_price is not None else None
    save_pct = item["saving_pct"]

    st.markdown(f"### 💊 {row.get(cols['name'], 'Medicine')}")
    a, b, c, d = st.columns(4)
    a.metric("Brand Price", money(brand_price))
    b.metric("Generic Price", money(generic_price))
    c.metric("You Save", money(save) if save is not None else "—")
    d.metric("Saving %", f"{save_pct:.1f}%" if save_pct is not None else "—")
    use_for = row.get(cols["use_for"]) if cols["use_for"] else "जानकारी उपलब्ध नहीं है"
    st.info(f"**Use For / किस काम की है:** {use_for}")


def expiry_checker():
    st.subheader("📅 Expiry Checker")
    st.caption("Expiry date डालिए और दवा की स्थिति तुरंत जानिए।")
    expiry = st.date_input("Expiry Date / समाप्ति की तारीख", value=date.today() + timedelta(days=30), key="expiry")
    today = date.today()
    if expiry < today:
        st.error("🔴 Expired / Expire हो चुकी है — इस दवा का इस्तेमाल न करें।")
    elif expiry <= today + timedelta(days=30):
        st.warning("🟠 Expiring Soon / जल्द expire होगी — pharmacist से check करें।")
    else:
        st.success("🟢 Safe / अभी safe है — फिर भी pack की date जरूर देखें।")


def report_form():
    st.subheader("🚩 Report Form / रिपोर्ट फॉर्म")
    st.caption("नकली दवा का शक हो तो details भेजें।")
    with st.form("report_form", clear_on_submit=True):
        medicine = st.text_input("Medicine / दवा")
        shop = st.text_input("Shop / दुकान")
        city = st.text_input("City / शहर")
        submitted = st.form_submit_button("Report Submit करें", type="primary")
    if submitted:
        if not all([medicine.strip(), shop.strip(), city.strip()]):
            st.error("कृपया सभी fields भरें।")
        else:
            file_exists = os.path.exists(REPORT_FILE)
            with open(REPORT_FILE, "a", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=["Medicine Name", "Medical Shop Name", "City", "Reported On"])
                if not file_exists:
                    writer.writeheader()
                writer.writerow({"Medicine Name": medicine.strip(), "Medical Shop Name": shop.strip(), "City": city.strip(), "Reported On": date.today().isoformat()})
            st.success("Report save हो गई। धन्यवाद! ✅")


st.markdown("""<style>
.main { background: #f8fbff; }
[data-testid="stMetricValue"] { color: #0f766e; }
.block-container { padding-top: 2rem; }
.hero { background: linear-gradient(135deg, #0f766e, #2563eb); color: white; padding: 1.4rem 1.6rem; border-radius: 18px; margin-bottom: 1.4rem; box-shadow: 0 8px 24px rgba(15, 118, 110, .18); }
.hero-title { font-size: 2.2rem; font-weight: 800; }
.hero-subtitle { font-size: 1rem; opacity: .94; margin-top: .25rem; }
</style>""", unsafe_allow_html=True)
st.markdown("<div class='hero'><div class='hero-title'>💊 DavaCheck</div><div class='hero-subtitle'>सही दवा चुनें, पैसे बचाएँ — Smart medicine price checker</div></div>", unsafe_allow_html=True)

rows, headers = load_medicines()
if not rows:
    st.warning("medicines.csv नहीं मिली या खाली है। कृपया file को app.py के साथ रखें।")
    st.stop()

cols = get_columns(headers)
if not cols["name"]:
    st.error("CSV में medicine name/brand/name column नहीं मिला।")
    st.stop()

items = []
for row in rows:
    brand = to_number(row.get(cols["brand_price"])) if cols["brand_price"] else None
    generic = to_number(row.get(cols["generic_price"])) if cols["generic_price"] else None
    saving = brand - generic if brand is not None and generic is not None else 0
    saving_pct = saving / brand * 100 if brand else None
    items.append({"row": row, "brand": brand, "generic": generic, "saving": saving, "saving_pct": saving_pct})

with st.sidebar:
    st.header("🔎 Search & Filter")
    search = st.text_input("Medicine Search / दवा खोजें", placeholder="जैसे Crocin")
    if cols["category"]:
        categories = sorted({str(row.get(cols["category"], "")).strip() for row in rows if row.get(cols["category"])})
        category = st.selectbox("Category / श्रेणी", ["All Categories / सभी"] + categories)
    else:
        category = "All Categories / सभी"

filtered = []
for item in items:
    row = item["row"]
    matches_search = not search.strip() or search.strip().lower() in str(row.get(cols["name"], "")).lower()
    matches_category = not cols["category"] or category.startswith("All") or str(row.get(cols["category"], "")).strip() == category
    if matches_search and matches_category:
        filtered.append(item)

st.subheader("🏆 Top 5 Money Saving Medicines / सबसे ज्यादा बचत")
top = sorted(items, key=lambda item: item["saving"], reverse=True)[:5]
if not top or top[0]["saving"] <= 0:
    st.info("Saving comparison के लिए Brand Price और Generic Price columns चाहिए।")
else:
    cards = st.columns(min(5, len(top)))
    for card, item in zip(cards, top):
        with card:
            st.markdown(f"**{item['row'].get(cols['name'], 'Medicine')}**")
            st.success(f"Save {money(item['saving'])}")
            if item["saving_pct"] is not None:
                st.caption(f"{item['saving_pct']:.1f}% बचत")

st.subheader("📊 Brand vs Generic Price / कीमत की तुलना")
chart_items = [item for item in (filtered or items) if item["brand"] is not None and item["generic"] is not None][:10]
if chart_items and PLOTLY_AVAILABLE:
    names = [str(item["row"].get(cols["name"], "Medicine")) for item in chart_items]
    fig = go.Figure([
        go.Bar(name="Brand Price / ब्रांड", x=names, y=[item["brand"] for item in chart_items], marker_color="#2563eb"),
        go.Bar(name="Generic Price / जेनेरिक", x=names, y=[item["generic"] for item in chart_items], marker_color="#14b8a6"),
    ])
    fig.update_layout(
        barmode="group",
        height=360,
        margin=dict(l=10, r=10, t=20, b=10),
        xaxis_title="Medicine / दवा",
        yaxis_title="Price (₹) / कीमत",
        legend_title="Price Type / प्रकार",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig, use_container_width=True)
elif chart_items:
    st.caption("Plotly installed नहीं है, इसलिए simple chart दिखाया जा रहा है।")
    chart_data = {
        "Brand Price / ब्रांड": {str(item["row"].get(cols["name"], "Medicine")): item["brand"] for item in chart_items},
        "Generic Price / जेनेरिक": {str(item["row"].get(cols["name"], "Medicine")): item["generic"] for item in chart_items},
    }
    st.bar_chart(chart_data)
else:
    st.info("Price chart दिखाने के लिए Brand Price और Generic Price data चाहिए।")

st.divider()
st.subheader("🔍 Medicine Details / दवा की जानकारी")
if search.strip() and not filtered:
    st.info("Medicine नहीं मिली। Spelling check करें या category बदलें।")
elif not search.strip():
    st.info("ऊपर search box में medicine name लिखिए।")
else:
    for item in filtered[:10]:
        show_medicine(item, cols)
        st.divider()

tab1, tab2 = st.tabs(["📅 Expiry Checker", "🚩 Fake Medicine Report"])
with tab1:
    expiry_checker()
with tab2:
    report_form()
