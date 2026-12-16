from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

ROOT = Path(__file__).parent
DATA = ROOT / "data"

st.set_page_config(page_title="D.D Variasi | BI & Analytics", page_icon="📊", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root { --ink:#172B4D; --muted:#718096; --line:#E7EDF5; --blue:#4169E1; --teal:#16A6A1; --canvas:#F3F6FB; }
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:radial-gradient(circle at 85% 0%,#EAF2FF 0,transparent 25%),var(--canvas);}
.block-container {padding-top:1.25rem;padding-bottom:3rem;max-width:1580px;}
h1,h2,h3 {color:var(--ink);letter-spacing:-.035em;font-family:'Manrope','DM Sans',sans-serif;}
h1 {font-weight:800;font-size:2.15rem;} h2,h3 {font-weight:800;}
[data-testid="stSidebar"] {background:linear-gradient(165deg,#101F38 0%,#172F50 55%,#1D4561 100%);border-right:1px solid rgba(255,255,255,.08);}
[data-testid="stSidebar"] * {color:#F5F8FC !important;}
[data-testid="stSidebar"] [data-testid="stFileUploader"] section {background:#203D5D;border:1px dashed #6383A3;border-radius:12px;}
[data-testid="stSidebar"] hr {border-color:rgba(255,255,255,.16);}
[data-testid="stSidebar"] [data-testid="stRadio"] label {padding:10px 12px;border-radius:11px;margin:3px 0;transition:all .2s;}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {background:rgba(255,255,255,.10);}
[data-testid="stMetric"] {background:linear-gradient(145deg,#FFFFFF 0%,#F9FBFF 100%);border:1px solid #E5ECF5;padding:19px 20px;border-radius:18px;box-shadow:0 8px 24px rgba(28,53,87,.055);min-height:122px;}
[data-testid="stMetricLabel"] {color:#718096;font-size:.82rem;font-weight:700;}
[data-testid="stMetricValue"] {color:#172B4D;font-family:'Manrope',sans-serif;font-weight:800;font-size:1.65rem;}
[data-testid="stMetricDelta"] {font-size:.78rem;}
div[data-testid="stDataFrame"] {border:1px solid #E5ECF5;border-radius:15px;overflow:hidden;background:#fff;box-shadow:0 6px 20px rgba(28,53,87,.035);}
div[data-testid="stPlotlyChart"] {background:#fff;border:1px solid #E7EDF5;border-radius:18px;padding:12px 12px 2px;box-shadow:0 8px 24px rgba(28,53,87,.045);}
.stSelectbox,.stMultiSelect,.stDateInput {border-radius:11px;}
.small-muted {color:#718096;font-size:.88rem;line-height:1.55;}
.insight {background:linear-gradient(105deg,#F0F5FF 0%,#F4FBFB 100%);border:1px solid #DCE8F5;border-left:4px solid #4169E1;padding:16px 19px;border-radius:14px;color:#29415F;margin:10px 0;line-height:1.6;box-shadow:0 5px 16px rgba(28,53,87,.025);}
.hero {position:relative;overflow:hidden;background:linear-gradient(112deg,#142844 0%,#1B4566 54%,#168B8B 100%);padding:31px 34px;border-radius:23px;color:#fff;margin:0 0 22px;box-shadow:0 16px 38px rgba(22,55,83,.18);}
.hero:after {content:'';position:absolute;width:330px;height:330px;border:1px solid rgba(255,255,255,.13);border-radius:50%;right:-85px;top:-185px;box-shadow:0 0 0 35px rgba(255,255,255,.035),0 0 0 75px rgba(255,255,255,.025);}
.hero-kicker {font-size:.72rem;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#BDE8E8;margin-bottom:11px;}
.hero-title {font-family:'Manrope',sans-serif;font-size:2.25rem;font-weight:800;letter-spacing:-.045em;line-height:1.12;color:white;max-width:800px;}
.hero-sub {font-size:.96rem;color:#DCEAF2;margin-top:11px;max-width:760px;line-height:1.6;}
.pill {display:inline-block;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.23);padding:6px 11px;border-radius:30px;font-size:.7rem;font-weight:800;letter-spacing:.06em;margin-top:17px;color:#fff;}
.section-kicker {color:#328B91;font-size:.69rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;margin:2px 0 3px;}
hr {border-color:#E4EAF2;margin:1.2rem 0;}
.stButton button {border-radius:11px;font-weight:700;}
[data-testid="stExpander"] {background:#fff;border:1px solid #E6ECF3;border-radius:14px;}
[data-testid="stCaptionContainer"] {color:#8290A3;}
@media (max-width: 900px) {.hero{padding:24px}.hero-title{font-size:1.75rem}.block-container{padding-left:1rem;padding-right:1rem}}

/* V2 visual refresh: stronger hierarchy, contrast and dashboard surfaces */
#MainMenu {visibility:hidden;} footer {visibility:hidden;}
/* Keep Streamlit header so its sidebar expand/collapse control remains available.
   Make the header blend into the dashboard instead of covering the brand area. */
[data-testid="stHeader"] {
    display:flex !important;
    visibility:visible !important;
    background:rgba(244,247,251,.96) !important;
    border-bottom:0 !important;
    box-shadow:none !important;
    height:2.75rem !important;
    z-index:999990 !important;
}
[data-testid="stHeader"] button,
[data-testid="stHeader"] [data-testid="stSidebarCollapsedControl"],
[data-testid="stHeader"] [data-testid="stSidebarNav"] {
    visibility:visible !important;
    opacity:1 !important;
}
[data-testid="stToolbar"] {visibility:hidden !important;}
[data-testid="stDecoration"] {display:none !important;}
[data-testid="stAppViewContainer"] > .main {padding-top:0 !important;}

.block-container {padding-top:1.35rem;max-width:1660px;padding-left:2.4rem;padding-right:2.4rem;}
.stApp {background:#F4F7FB;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#0B1730 0%,#142C4A 58%,#17485B 100%);}
[data-testid="stSidebar"] > div:first-child {padding-top:1.4rem;}
[data-testid="stSidebar"] [data-testid="stRadio"] > label {font-size:.68rem;letter-spacing:.14em;font-weight:800;color:#8DA8C2!important;margin:8px 0 7px;}
[data-testid="stSidebar"] [role="radiogroup"] {gap:6px;}
[data-testid="stSidebar"] [role="radiogroup"] label {background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.045);padding:11px 13px!important;border-radius:12px!important;}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:linear-gradient(100deg,rgba(48,112,220,.38),rgba(24,166,160,.20));border:1px solid rgba(112,177,255,.42);box-shadow:inset 3px 0 #56B7D5;}
[data-testid="stMetric"] {position:relative;background:#fff;border:1px solid #E5EBF3;border-radius:17px;padding:19px 20px 17px;box-shadow:0 9px 25px rgba(24,45,76,.065);min-height:132px;}
[data-testid="stMetric"]:before {content:"";position:absolute;left:0;top:17px;bottom:17px;width:4px;border-radius:0 5px 5px 0;background:linear-gradient(180deg,#356AE6,#20B5AE);}
[data-testid="stMetricLabel"] p {font-size:.76rem;font-weight:800;letter-spacing:.045em;text-transform:uppercase;color:#718198;}
[data-testid="stMetricValue"] {font-size:1.85rem;font-weight:800;letter-spacing:-.045em;color:#142C4A;}
[data-testid="stPlotlyChart"] {background:#fff;border:1px solid #E5EBF3;border-radius:18px;padding:12px 14px 3px;box-shadow:0 8px 24px rgba(24,45,76,.045);}
[data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] {gap:1.1rem;}
[data-testid="stDataFrame"] {background:#fff;border:1px solid #E5EBF3;border-radius:15px;overflow:hidden;}
.stButton button {background:#173B5B;color:#fff;border:0;border-radius:12px;padding:.58rem 1rem;font-weight:800;}
.stButton button:hover {background:#245D83;color:#fff;border:0;}
.stSelectbox [data-baseweb="select"] > div,.stMultiSelect [data-baseweb="select"] > div {border-radius:11px;border-color:#DCE5EF;}
.hero {padding:35px 38px 32px;border-radius:25px;background:radial-gradient(circle at 86% 20%,rgba(65,196,188,.30),transparent 22%),linear-gradient(116deg,#101F3A 0%,#173B5D 55%,#117C82 100%);box-shadow:0 18px 44px rgba(16,42,69,.20);margin-bottom:26px;}
.hero:before {content:'DD';position:absolute;right:7%;bottom:-65px;font-family:Manrope,sans-serif;font-size:13rem;font-weight:800;letter-spacing:-.12em;color:rgba(255,255,255,.045);}
.hero:after {width:390px;height:390px;right:-100px;top:-230px;box-shadow:0 0 0 42px rgba(255,255,255,.035),0 0 0 88px rgba(255,255,255,.025);}
.hero-kicker {display:inline-block;padding:7px 11px;background:rgba(117,220,216,.12);border:1px solid rgba(166,239,233,.22);border-radius:30px;color:#B9F1EC;font-size:.66rem;}
.hero-title {font-size:2.65rem;max-width:900px;}
.hero-sub {font-size:1rem;max-width:700px;color:#D4E6F2;}
.pill {background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.19);}
.section-kicker {font-size:.65rem;letter-spacing:.17em;color:#138C91;}
h2,h3 {letter-spacing:-.045em;}
.stSubheader {margin-top:.25rem;}
.insight {background:linear-gradient(110deg,#EAF2FF 0%,#EFFAF8 100%);border:1px solid #D9E7F2;border-left:4px solid #18A5A0;border-radius:15px;padding:17px 20px;box-shadow:0 8px 20px rgba(24,45,76,.035);}
@media(max-width:900px){.block-container{padding-left:1rem;padding-right:1rem}.hero{padding:25px}.hero-title{font-size:1.9rem}}

/* Always-visible upload controls in the dark sidebar */
[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background: rgba(255,255,255,.075) !important;
    border: 1px dashed rgba(177,211,235,.62) !important;
    border-radius: 14px !important;
    padding: 14px !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] section > div {
    color: #EAF3FC !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] button,
[data-testid="stSidebar"] [data-testid="stFileUploader"] button[kind="secondary"] {
    background: linear-gradient(105deg,#3D76E8 0%,#16A6A1 100%) !important;
    color: #FFFFFF !important;
    border: 0 !important;
    border-radius: 10px !important;
    min-height: 42px !important;
    padding: 0 18px !important;
    font-weight: 800 !important;
    box-shadow: 0 5px 14px rgba(0,0,0,.18) !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] button * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] button:hover {
    filter: brightness(1.10) !important;
    transform: translateY(-1px);
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] small,
[data-testid="stSidebar"] [data-testid="stFileUploader"] [data-testid="stFileUploaderDropzoneInstructions"] {
    color: #D6E5F2 !important;
}
</style>
""", unsafe_allow_html=True)

# Palette: premium navy, cobalt and teal.
NAVY = "#193B5B"
BLUE = "#356AE6"
TEAL = "#19A7A0"
SLATE = "#8292A6"
PALE = "#DCE5EE"

@st.cache_data
def read_csv(path):
    return pd.read_csv(path)

def load(name):
    return read_csv(DATA / name)

def clean_sales(df):
    required = {"date", "sales_group", "quantity_sold"}
    if not required.issubset(df.columns):
        raise ValueError("Data penjualan wajib memiliki kolom date, sales_group, quantity_sold.")
    d = df.copy()
    d["date"] = pd.to_datetime(d["date"], errors="coerce")
    d["quantity_sold"] = pd.to_numeric(d["quantity_sold"], errors="coerce")
    d = d.dropna(subset=["date", "sales_group", "quantity_sold"])
    d = d[d["quantity_sold"] >= 0]
    d["sales_group"] = d["sales_group"].astype(str).str.strip()
    d["day_name"] = d["date"].dt.day_name()
    d["is_weekend"] = d["date"].dt.dayofweek >= 5
    return d

def fmt(n, decimals=0):
    return f"{n:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def chart_layout(fig, height=360):
    fig.update_layout(
        height=height, margin=dict(l=12,r=12,t=30,b=12),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="white",
        font=dict(family="DM Sans", color="#42536B", size=12),
        legend_title_text="", hoverlabel=dict(bgcolor="#172B4D",font_color="white"),
        title_font=dict(family="Manrope",size=15,color="#172B4D"),
        colorway=[BLUE,TEAL,"#8B9CF4","#E7A85B","#7C8DA5"],
    )
    fig.update_xaxes(showgrid=False, linecolor="#E2E8F0")
    fig.update_yaxes(gridcolor="#EEF2F6", zeroline=False)
    return fig

def section_title(title, subtitle=None):
    st.markdown('<div class="section-kicker">INSIGHTS & PERFORMANCE</div>', unsafe_allow_html=True)
    st.subheader(title)
    if subtitle:
        st.markdown(f'<div class="small-muted">{subtitle}</div>', unsafe_allow_html=True)

st.markdown("""<div style="display:flex;align-items:center;justify-content:space-between;margin:0 2px 13px 2px;gap:12px;">
<div style="display:flex;align-items:center;gap:10px;"><div style="width:34px;height:34px;border-radius:11px;background:linear-gradient(145deg,#1A4770,#19A7A0);display:flex;align-items:center;justify-content:center;color:white;font-weight:900;font-size:14px;box-shadow:0 5px 14px rgba(24,95,130,.2);">DD</div><div style="font-size:.82rem;font-weight:800;letter-spacing:.04em;color:#203A59;">D.D VARIASI</div></div>
<div style="display:flex;align-items:center;gap:8px;"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#20A69A;"></span><span style="font-size:.7rem;font-weight:800;letter-spacing:.08em;color:#63758C;">ANALYTICS WORKSPACE</span></div></div>""", unsafe_allow_html=True)

st.markdown('''<div class="hero">
  <div class="hero-kicker">BUSINESS INTELLIGENCE · DATA ANALYTICS</div>
  <div class="hero-title">D.D Variasi<br>Business Intelligence</div>
  <div class="hero-sub">Pahami performa penjualan, temukan pola permintaan, dan gunakan proyeksi untuk mendukung keputusan bisnis yang lebih terarah.</div>
  <span class="pill">ANALYTICS WORKSPACE &nbsp; · &nbsp; DECISION SUPPORT</span>
</div>''', unsafe_allow_html=True)

# Upload sources are explicitly analyst-controlled and session scoped.
with st.sidebar:
    st.markdown("<div style='font-size:1.05rem;font-weight:800;letter-spacing:-.02em;color:#FFFFFF;margin:0 0 3px;'>Data workspace</div><div style='font-size:.72rem;color:#9DB4C9;margin-bottom:16px;'>Manage your analytics sources</div>", unsafe_allow_html=True)
    sales_file = st.file_uploader("Unggah data penjualan (CSV)", type="csv", help="Kolom wajib: date, sales_group, quantity_sold")
    master_file = st.file_uploader("Unggah product master (CSV)", type="csv", help="Kolom kategori: base_product, category")
    forecast_file = st.file_uploader("Unggah forecast harian (CSV)", type="csv", help="Kolom wajib: date, sales_group, forecast_qty")
    st.caption("Unggahan berlaku untuk sesi aktif dan tidak mengubah file sumber.")
    st.divider()
    page = st.radio("ANALYSIS PAGES", [
        "Business Overview", "Sales Performance", "Demand Patterns",
        "Forecast Analytics", "Model Evaluation", "Business Insights"
    ])
    st.divider()
    st.caption("D.D Variasi · Business Intelligence")

try:
    sales_raw = pd.read_csv(sales_file) if sales_file else load("sales_transactions.csv")
    master = pd.read_csv(master_file) if master_file else load("product_master.csv")
    forecast = pd.read_csv(forecast_file) if forecast_file else load("output_model/forecast_daily_next28d.csv")
    sales = clean_sales(sales_raw)
except Exception as e:
    st.error(f"Gagal memuat data: {e}")
    st.stop()

# Product master mapping: sales group represents a base-product family, not an individual SKU.
if {"base_product","category"}.issubset(master.columns):
    master_map = master.dropna(subset=["base_product"]).drop_duplicates("base_product").set_index("base_product")["category"].to_dict()
else:
    master_map = {}
aliases = {"Spion":"Spion motor", "Chainlube":"Chainlube (pelumas rantai)"}
sales["base_product_key"] = sales["sales_group"].replace(aliases)
sales["category"] = sales["base_product_key"].map(master_map).fillna("Belum dipetakan")

# Global filters.
with st.sidebar:
    st.markdown("<div style='font-size:.68rem;font-weight:800;letter-spacing:.14em;color:#9DB4C9;margin:8px 0 10px;'>REFINE YOUR VIEW</div>", unsafe_allow_html=True)
    min_d, max_d = sales.date.min().date(), sales.date.max().date()
    date_range = st.date_input("Periode analisis", value=(min_d,max_d), min_value=min_d, max_value=max_d)
    if not isinstance(date_range, tuple) or len(date_range) != 2:
        date_range = (date_range, date_range)
    categories = sorted(sales.category.unique().tolist())
    cats = st.multiselect("Kategori", categories, default=categories)
    groups = sorted(sales.sales_group.unique().tolist())
    chosen_groups = st.multiselect("Kelompok produk", groups, default=groups)

filtered = sales[
    sales.date.dt.date.between(date_range[0],date_range[1])
    & sales.category.isin(cats)
    & sales.sales_group.isin(chosen_groups)
].copy()
if filtered.empty:
    st.warning("Tidak ada data yang sesuai dengan filter. Ubah periode atau pilihan kategori/produk.")
    st.stop()

# Common aggregations.
total_units = int(filtered.quantity_sold.sum())
n_days = filtered.date.dt.date.nunique()
daily_avg = total_units / max(n_days,1)
product_totals = filtered.groupby("sales_group").quantity_sold.sum().sort_values(ascending=False)
top_name = product_totals.index[0]
top_units = int(product_totals.iloc[0])
active_share = (filtered.loc[filtered.quantity_sold > 0, "date"].dt.date.nunique()/max(n_days,1))*100
monthly = filtered.assign(month=filtered.date.dt.to_period("M").dt.to_timestamp()).groupby("month",as_index=False).quantity_sold.sum()

if page == "Business Overview":
    section_title("Executive business overview", "Ringkasan performa pada periode dan segmen yang dipilih.")
    a,b,c,d = st.columns(4)
    a.metric("Total unit terjual",fmt(total_units))
    b.metric("Rata-rata unit / hari",fmt(daily_avg,2))
    c.metric("Kelompok produk terjual",fmt(filtered.sales_group.nunique()))
    d.metric("Produk dengan penjualan tertinggi",top_name, f"{fmt(top_units)} unit")
    st.divider()
    l,r = st.columns([1.45,1])
    with l:
        section_title("Monthly sales trend","Akumulasi unit penjualan per bulan.")
        fig=px.line(monthly,x="month",y="quantity_sold",markers=True,
                    labels={"month":"Bulan","quantity_sold":"Unit terjual"})
        fig.update_traces(line_color=BLUE,line_width=3,marker_size=7)
        st.plotly_chart(chart_layout(fig,350),use_container_width=True)
    with r:
        section_title("Sales contribution by category","Kontribusi unit terjual pada kategori yang terpetakan.")
        cat=filtered.groupby("category",as_index=False).quantity_sold.sum()
        fig=px.pie(cat,names="category",values="quantity_sold",hole=.62,
                   color_discrete_sequence=[NAVY,BLUE,TEAL,SLATE,PALE])
        fig.update_traces(textposition="inside",textinfo="percent")
        st.plotly_chart(chart_layout(fig,350),use_container_width=True)
    section_title("Executive readout","Interpretasi otomatis berbasis agregasi yang terlihat pada filter.")
    share=top_units/max(total_units,1)*100
    st.markdown(f'<div class="insight">Kelompok produk dengan unit penjualan tertinggi adalah <b>{top_name}</b>, '
                f'dengan {fmt(top_units)} unit atau sekitar {share:.1f}% dari total unit pada periode terpilih. '
                f'Rata-rata penjualan keseluruhan adalah {daily_avg:.2f} unit per hari.</div>',unsafe_allow_html=True)
    st.caption("Interpretasi bersifat deskriptif dan menunjukkan pola pada periode yang dipilih.")

elif page == "Sales Performance":
    section_title("Sales performance analysis","Melihat kontribusi produk, konsentrasi penjualan, dan perubahan antarbulan.")
    left,right=st.columns([1.3,1])
    rank=filtered.groupby("sales_group",as_index=False).quantity_sold.sum().sort_values("quantity_sold",ascending=False)
    rank["share_pct"]=rank.quantity_sold/max(rank.quantity_sold.sum(),1)*100
    rank["cumulative_share_pct"]=rank.share_pct.cumsum()
    with left:
        section_title("Product ranking","Urutan kelompok produk berdasarkan total unit.")
        fig=px.bar(rank.head(12).sort_values("quantity_sold"),x="quantity_sold",y="sales_group",
                   orientation="h",labels={"quantity_sold":"Unit terjual","sales_group":"Kelompok produk"},
                   color_discrete_sequence=[BLUE])
        st.plotly_chart(chart_layout(fig,430),use_container_width=True)
    with right:
        section_title("Contribution concentration","Persentase kontribusi kumulatif.")
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=rank["rank"] if "rank" in rank else list(range(1,len(rank)+1)),
                                 y=rank.cumulative_share_pct,mode="lines+markers",
                                 line=dict(color=TEAL,width=3),name="Kumulatif"))
        fig.add_hline(y=80,line_dash="dash",line_color=SLATE,annotation_text="80%")
        fig.update_layout(xaxis_title="Peringkat produk",yaxis_title="Kontribusi kumulatif (%)",yaxis_range=[0,105])
        st.plotly_chart(chart_layout(fig,430),use_container_width=True)
    section_title("Monthly comparison","Perbandingan total unit penjualan antarbulan.")
    st.dataframe(monthly.rename(columns={"month":"Bulan","quantity_sold":"Total unit"}),use_container_width=True,hide_index=True)
    st.caption("Gunakan periode dan segmen yang dipilih untuk membaca perubahan performa secara konsisten.")

elif page == "Demand Patterns":
    section_title("Demand patterns","Analisis variasi permintaan menurut hari dan kelompok produk.")
    weekday_order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    day_labels={"Monday":"Senin","Tuesday":"Selasa","Wednesday":"Rabu","Thursday":"Kamis","Friday":"Jumat","Saturday":"Sabtu","Sunday":"Minggu"}
    by_day=filtered.groupby(filtered.date.dt.day_name()).quantity_sold.agg(["mean","std","count"]).reindex(weekday_order).reset_index(names="day")
    by_day["Hari"]=by_day.day.map(day_labels)
    weekend=filtered.assign(period=filtered.date.dt.dayofweek.map(lambda x:"Akhir pekan" if x>=5 else "Hari kerja"))
    by_period=weekend.groupby("period",as_index=False).quantity_sold.mean()
    l,r=st.columns(2)
    with l:
        section_title("Average demand by day","Rata-rata unit terjual per tanggal dalam tiap hari.")
        fig=px.bar(by_day,x="Hari",y="mean",error_y="std",labels={"mean":"Rata-rata unit","Hari":"Hari"},
                   color_discrete_sequence=[BLUE])
        st.plotly_chart(chart_layout(fig,350),use_container_width=True)
    with r:
        section_title("Weekday vs weekend","Rata-rata unit per baris tanggal.")
        fig=px.bar(by_period,x="period",y="quantity_sold",labels={"period":"Periode","quantity_sold":"Rata-rata unit"},
                   color_discrete_sequence=[TEAL])
        st.plotly_chart(chart_layout(fig,350),use_container_width=True)
    section_title("Demand variability by product","Produk dengan variasi penjualan harian lebih tinggi perlu ditinjau lebih lanjut.")
    variability=filtered.groupby("sales_group").quantity_sold.agg(mean_daily="mean",std_daily="std",max_daily="max").fillna(0).reset_index()
    variability["cv_pct"]=variability.std_daily/variability.mean_daily.replace(0,pd.NA)*100
    variability=variability.sort_values("cv_pct",ascending=False)
    st.dataframe(variability.rename(columns={"sales_group":"Kelompok produk","mean_daily":"Rata-rata/hari",
                    "std_daily":"Std deviasi","max_daily":"Maksimum/hari","cv_pct":"CV (%)"}).round(2),
                 use_container_width=True,hide_index=True)
    st.caption("CV = standar deviasi / rata-rata. Nilai tinggi menunjukkan variasi relatif lebih besar; bukan bukti penyebab tertentu.")

elif page == "Forecast Analytics":
    section_title("Demand forecast analytics","Proyeksi permintaan 28 hari dari file forecast yang disediakan tim.")
    req={"date","sales_group","forecast_qty"}
    if not req.issubset(forecast.columns):
        st.error("Kolom forecast wajib: date, sales_group, forecast_qty.")
    else:
        fc=forecast.copy()
        fc["date"]=pd.to_datetime(fc.date,errors="coerce")
        fc["forecast_qty"]=pd.to_numeric(fc.forecast_qty,errors="coerce")
        fc=fc.dropna(subset=["date","forecast_qty"])
        fc=fc[fc.sales_group.isin(chosen_groups)]
        if not fc.empty:
            fc_total=fc.groupby("date",as_index=False).forecast_qty.sum()
            st.metric("Total proyeksi dalam file",f"{fc.forecast_qty.sum():,.1f} unit")
            fig=px.line(fc_total,x="date",y="forecast_qty",markers=True,
                        labels={"date":"Tanggal","forecast_qty":"Prediksi unit"})
            fig.update_traces(line_color=BLUE,line_width=3)
            st.plotly_chart(chart_layout(fig,380),use_container_width=True)
            l,r=st.columns(2)
            with l:
                section_title("Forecast by product","Total proyeksi selama horizon yang tersedia.")
                by_product=fc.groupby("sales_group",as_index=False).forecast_qty.sum().sort_values("forecast_qty",ascending=False)
                fig=px.bar(by_product.head(12).sort_values("forecast_qty"),x="forecast_qty",y="sales_group",
                           orientation="h",labels={"forecast_qty":"Prediksi unit","sales_group":"Kelompok produk"},
                           color_discrete_sequence=[TEAL])
                st.plotly_chart(chart_layout(fig,400),use_container_width=True)
            with r:
                section_title("Forecast by week","Agregasi proyeksi berdasarkan nomor minggu.")
                if "minggu_ke" in fc:
                    weekly=fc.groupby("minggu_ke",as_index=False).forecast_qty.sum()
                    fig=px.bar(weekly,x="minggu_ke",y="forecast_qty",labels={"minggu_ke":"Minggu ke-","forecast_qty":"Prediksi unit"},
                               color_discrete_sequence=[BLUE])
                    st.plotly_chart(chart_layout(fig,400),use_container_width=True)
            st.caption("Proyeksi merupakan keluaran model yang sudah disediakan; halaman ini tidak melatih ulang model.")
        else:
            st.warning("Tidak ada baris forecast untuk produk yang dipilih.")

elif page == "Model Evaluation":
    section_title("Model evaluation","Metrik evaluasi model dari artefak hasil eksperimen tim.")
    eval_path=DATA/"output_model"/"model_comparison_test.csv"
    if eval_path.exists():
        ev=load("output_model/model_comparison_test.csv")
        preferred=["model","MAPE_mingguan","WAPE_mingguan","MAPE_harian","MAE_harian","MAPE_total_harian"]
        st.dataframe(ev[preferred].round(2),use_container_width=True,hide_index=True)
        metric=st.selectbox("Metrik untuk dibandingkan",["WAPE_mingguan","MAPE_mingguan","MAPE_harian","MAE_harian","MAPE_total_harian"])
        fig=px.bar(ev.sort_values(metric),x=metric,y="model",orientation="h",
                   labels={metric:metric.replace("_"," "),"model":"Model"},
                   color_discrete_sequence=[BLUE])
        st.plotly_chart(chart_layout(fig,390),use_container_width=True)
        best=ev.loc[ev[metric].idxmin()]
        st.markdown(f'<div class="insight">Pada metrik <b>{metric}</b>, nilai terendah pada tabel adalah model '
                    f'<b>{best["model"]}</b> ({best[metric]:.2f}). Pemilihan model tetap perlu mempertimbangkan '
                    f'konsistensi antar-fold dan kebutuhan bisnis.</div>',unsafe_allow_html=True)
    folds_path=DATA/"output_model"/"model_evaluation_all_folds.csv"
    if folds_path.exists():
        with st.expander("Lihat evaluasi seluruh fold"):
            folds=load("output_model/model_evaluation_all_folds.csv")
            st.dataframe(folds,use_container_width=True,hide_index=True)
    st.caption("MAPE dapat sensitif terhadap nilai aktual nol/kecil. Baca bersama WAPE dan MAE, bukan sendirian.")

elif page == "Business Insights":
    section_title("Business insights & decision support","Mengubah temuan deskriptif dan prediksi menjadi pertanyaan keputusan.")
    rank=filtered.groupby("sales_group").quantity_sold.sum().sort_values(ascending=False)
    top=rank.index[0]
    bottom=rank.index[-1]
    total=rank.sum()
    top_share=rank.iloc[0]/max(total,1)*100
    daily=filtered.groupby("date").quantity_sold.sum()
    wk=filtered.assign(period=filtered.date.dt.dayofweek.map(lambda x:"Akhir pekan" if x>=5 else "Hari kerja")).groupby("period").quantity_sold.mean()
    st.markdown("#### Temuan dari filter saat ini")
    st.markdown(f'<div class="insight"><b>Kontributor terbesar:</b> {top} menyumbang {top_share:.1f}% dari unit terjual pada periode terpilih.</div>',unsafe_allow_html=True)
    st.markdown(f'<div class="insight"><b>Volume terendah:</b> {bottom} memiliki unit terjual paling rendah pada kelompok yang terpilih. '
                'Perlu ditinjau bersama margin, ketersediaan, dan karakteristik produk sebelum keputusan pengurangan stok.</div>',unsafe_allow_html=True)
    if "Hari kerja" in wk.index and "Akhir pekan" in wk.index:
        delta=wk["Akhir pekan"]-wk["Hari kerja"]
        pct=delta/max(wk["Hari kerja"],0.0001)*100
        direction="lebih tinggi" if delta>0 else "lebih rendah"
        st.markdown(f'<div class="insight"><b>Perbedaan akhir pekan:</b> rata-rata unit per tanggal pada akhir pekan '
                    f'{abs(pct):.1f}% {direction} dibanding hari kerja pada data terpilih.</div>',unsafe_allow_html=True)
    st.markdown("#### Rekomendasi analitis")
    st.write("1. Prioritaskan peninjauan kelompok produk dengan kontribusi penjualan tinggi untuk menjaga ketersediaan.")
    st.write("2. Tinjau kelompok dengan permintaan rendah bersama data margin, umur stok, dan keputusan assortment; penjualan rendah saja belum cukup untuk menyimpulkan overstock.")
    st.write("3. Gunakan forecast 4 minggu sebagai masukan perencanaan, lalu validasi dengan stok aktual dan lead time supplier sebelum menentukan jumlah pembelian.")
    st.write("4. Bandingkan pola hari kerja dan akhir pekan saat menentukan jadwal pemantauan atau replenishment.")
    st.info("Untuk analisis finansial dan persediaan yang lebih lengkap, lengkapi product master dengan harga beli, harga jual, lead time pemasok, serta data stok aktual per SKU.")
    st.caption("Insight merupakan dukungan analitis. Validasi keputusan operasional dengan data transaksi, persediaan, dan kondisi pemasok yang mutakhir.")

st.divider()
with st.expander("Data dictionary & coverage"):
    st.write(f"Penjualan valid: **{len(sales):,} baris** · tanggal: **{sales.date.min().date()} – {sales.date.max().date()}** · kelompok produk: **{sales.sales_group.nunique()}**")
    st.write(f"Baris pada filter: **{len(filtered):,}** · kategori belum dipetakan: **{(sales.category=='Belum dipetakan').sum():,}**")
    st.write("Grain data penjualan: tanggal × sales_group. `sales_group` adalah kelompok produk dan tidak otomatis setara dengan SKU individual di product master.")
    st.dataframe(filtered.head(30),use_container_width=True,hide_index=True)
