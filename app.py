import streamlit as st
import pandas as pd
import numpy as np
import json
import os
import textwrap
import plotly.express as px
import plotly.graph_objects as go
from recommendation_evolution_module import show_recommendation_evolution_workstation
from anomaly_intelligence_module import show_anomaly_intelligence_workstation
from explainability_center_module import show_explainability_center

# ----------------------------------------------------
# 1. Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="InvestIQ — Investment Operating System",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------
# 2. Custom Stylesheet (Premium Dark Mode)
# ----------------------------------------------------
def apply_custom_style():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
        
        /* Apply Outfit font to everything */
        html, body, [class*="css"], .stMarkdown {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Metric HUD Card Styling */
        .hud-card {
            background: #1E293B !important; /* Solid dark slate for maximum readability */
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            border-radius: 12px;
            padding: 16px 12px;
            text-align: center;
            box-shadow: 0 4px 25px rgba(0, 0, 0, 0.4);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
            margin-bottom: 15px;
            min-height: 105px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            color: #F1F5F9 !important; /* Enforce high-contrast readability */
        }
        .hud-card:hover {
            border-color: rgba(0, 230, 118, 0.5);
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(0, 230, 118, 0.25);
        }
        .hud-title {
            font-size: 0.75rem !important; /* Professional title hierarchy */
            color: #CBD5E1 !important;    /* Light slate color for high readability contrast */
            font-weight: 600 !important;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 6px;
        }
        .hud-value {
            font-size: 1.45rem !important; /* Scaled down from 2.2rem to prevent text wrapping/clipping */
            font-weight: 700 !important;
            color: #FFFFFF !important;
            line-height: 1.2;
            word-wrap: break-word;
            overflow-wrap: break-word;
        }
        
        /* Market Outlook Card */
        .outlook-card {
            background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%) !important;
            border-left: 5px solid #00E676;
            border-radius: 8px;
            padding: 24px;
            margin-bottom: 25px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.3);
            border-top: 1px solid rgba(255,255,255,0.08);
            border-right: 1px solid rgba(255,255,255,0.08);
            border-bottom: 1px solid rgba(255,255,255,0.08);
            color: #F1F5F9 !important;
        }
        
        /* Stock Card grid styling */
        .stock-card {
            background: #1E293B !important; /* Solid dark color to prevent light-theme bleeding */
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 15px;
            box-shadow: 0 6px 22px rgba(0, 0, 0, 0.35);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
            color: #F1F5F9 !important; /* Enforce high-contrast readability */
        }
        .stock-card:hover {
            border-color: rgba(0, 230, 118, 0.45);
            transform: translateY(-4px);
            box-shadow: 0 12px 30px rgba(0, 230, 118, 0.2);
        }
        
        /* Custom Pill Badges */
        .badge {
            border-radius: 12px;
            padding: 4px 12px;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            display: inline-block;
        }
        .badge-strong-buy {
            background-color: rgba(0, 230, 118, 0.2);
            color: #00E676;
            border: 1px solid rgba(0, 230, 118, 0.5);
        }
        .badge-buy {
            background-color: rgba(0, 176, 255, 0.2);
            color: #00B0FF;
            border: 1px solid rgba(0, 176, 255, 0.5);
        }
        .badge-hold {
            background-color: rgba(255, 160, 0, 0.2);
            color: #FFA000;
            border: 1px solid rgba(255, 160, 0, 0.5);
        }
        .badge-reduce {
            background-color: rgba(233, 30, 99, 0.2);
            color: #E91E63;
            border: 1px solid rgba(233, 30, 99, 0.5);
        }
        .badge-avoid {
            background-color: rgba(244, 67, 54, 0.2);
            color: #F44336;
            border: 1px solid rgba(244, 67, 54, 0.5);
        }
        
        /* Custom progress bar for Intelligence Score */
        .progress-container {
            background-color: rgba(255, 255, 255, 0.08);
            border-radius: 10px;
            height: 8px;
            width: 100%;
            margin-top: 6px;
            overflow: hidden;
        }
        .progress-bar {
            background: linear-gradient(90deg, #00B0FF 0%, #00E676 100%);
            border-radius: 10px;
            height: 100%;
        }
        
        /* Watchlist vertical card */
        .watchlist-card {
            background: #151D30 !important;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            padding: 16px;
            margin-bottom: 12px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
            transition: all 0.25s ease;
            color: #F1F5F9 !important; /* Enforce high-contrast readability */
        }
        .watchlist-card:hover {
            border-color: rgba(0, 176, 255, 0.4);
            background: #1E293B !important;
            transform: translateX(2px);
        }
        
        /* Section Title Line */
        .section-header {
            font-size: 1.6rem;
            font-weight: 700;
            border-bottom: 2px solid rgba(255,255,255,0.08);
            padding-bottom: 10px;
            margin-bottom: 20px;
            color: #FFFFFF;
        }
        
        /* Prevent Streamlit Metric text truncation */
        [data-testid="stMetric"] {
            overflow: visible !important;
            height: auto !important;
        }
        [data-testid="stMetricValue"], 
        [data-testid="stMetricValue"] > div, 
        [data-testid="stMetricValue"] * {
            font-size: 1.35rem !important;
            white-space: normal !important;
            word-break: break-word !important;
            overflow-wrap: break-word !important;
            text-overflow: clip !important;
            line-height: 1.25 !important;
        }
        [data-testid="stMetricLabel"], 
        [data-testid="stMetricLabel"] > div,
        [data-testid="stMetricLabel"] * {
            white-space: normal !important;
            overflow-wrap: break-word !important;
        }
        </style>
    """, unsafe_allow_html=True)

# ----------------------------------------------------
# 3. Data Ingestion & Caching
# ----------------------------------------------------
@st.cache_data
def load_dashboard_data():
    # Relative paths to project files
    snapshot_path = "data/processed/dashboard_snapshot.json"
    top_opp_path = "data/processed/top_opportunities.csv"
    watchlist_path = "data/processed/watchlist_candidates.csv"
    master_path = "data/processed/investment_intelligence_master.parquet"
    
    with open(snapshot_path, "r", encoding="utf-8") as f:
        snapshot = json.load(f)
        
    top_opp = pd.read_csv(top_opp_path)
    watchlist = pd.read_csv(watchlist_path)
    master = pd.read_parquet(master_path)
    
    # Replace Avoid with Sell in recommendations globally for standard investment naming conventions
    for df in [master, top_opp, watchlist]:
        if "Recommendation_Final" in df.columns:
            df["Recommendation_Final"] = df["Recommendation_Final"].replace("Avoid", "Sell")
        if "Recommendation" in df.columns:
            df["Recommendation"] = df["Recommendation"].replace("Avoid", "Sell")
            
    # Preprocess Data
    master["Intelligence_Score_Pct"] = master["Intelligence_Score"] * 100
    top_opp["Intelligence_Score_Pct"] = top_opp["Intelligence_Score"] * 100
    watchlist["Intelligence_Score_Pct"] = watchlist["Intelligence_Score"] * 100
    
    return snapshot, top_opp, watchlist, master

# Load data files
try:
    snapshot, top_opp, watchlist, master = load_dashboard_data()
except Exception as e:
    st.error(f"Error loading dashboard data: {e}")
    st.info("Make sure you are running the app from the root directory containing data/processed/")
    st.stop()

# Helper function to get badge class based on recommendation
def get_badge_class(rec):
    rec_clean = str(rec).lower().strip()
    if "strong buy" in rec_clean:
        return "badge-strong-buy"
    elif "buy" in rec_clean:
        return "badge-buy"
    elif "hold" in rec_clean:
        return "badge-hold"
    elif "reduce" in rec_clean:
        return "badge-reduce"
    else:
        return "badge-avoid"

# ----------------------------------------------------
# 4. Multi-Page Functions
# ----------------------------------------------------

def show_investment_intelligence_center():
    apply_custom_style()
    
    st.title("🎯 Investment Intelligence Center")
    st.markdown("<p style='color: #CBD5E1; font-size: 1.1rem; margin-top: -10px;'>InvestIQ Institutional Command Console</p>", unsafe_allow_html=True)
    
    # ------------------------------------------------
    # A. HUD Metrics Header
    # ------------------------------------------------
    col_hud1, col_hud2, col_hud3, col_hud4, col_hud5 = st.columns(5)
    
    with col_hud1:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Market Health Score</div>
                <div class="hud-value" style="color: #00E676;">{snapshot['market_health_score']:.1f}<span style='font-size:0.95rem; color:#CBD5E1;'> /100</span></div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_hud2:
        # Compute dynamic dominant regime
        regime_counts = master["market_regime"].value_counts()
        dominant_regime = regime_counts.index[0]
        regime_color = "#00E676" if dominant_regime == "Bull" else ("#FFA000" if dominant_regime == "Sideways" else "#FF3D00")
        
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Current Regime</div>
                <div class="hud-value" style="color: {regime_color};">{dominant_regime}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_hud3:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Top Sector</div>
                <div class="hud-value" style="color: #00B0FF; font-size: 1.25rem;">{snapshot['top_sector']}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_hud4:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Best Stock</div>
                <div class="hud-value" style="color: #FFFFFF; font-size: 1.25rem;">{snapshot['best_stock']}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_hud5:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Total Anomalies</div>
                <div class="hud-value" style="color: #FFA000;">{snapshot['total_anomalies']:,}</div>
            </div>
        """, unsafe_allow_html=True)

    # ------------------------------------------------
    # B. AI Chief Strategist Outlook
    # ------------------------------------------------
    st.markdown(f"""
        <div class="outlook-card">
            <h3 style="color: #00E676; margin-top: 0; font-size: 1.25rem;">🧠 AI Chief Strategist Outlook</h3>
            <p style="font-size: 1.1rem; color: #F1F5F9; line-height: 1.6; margin-bottom: 0;">
                The market is trading in a <strong>{dominant_regime} consolidation regime</strong> with a Market Health Score of <strong>{snapshot['market_health_score']:.1f}/100</strong>. 
                Leadership is currently concentrated in <strong>{snapshot['top_sector']}</strong>, which shows strong resilience. 
                Risk profiles remain moderate with a total of <strong>{snapshot['total_anomalies']:,}</strong> historical risk and volatility anomalies logged. 
                Several high-conviction opportunities exist, led by <strong>{snapshot['best_stock']}</strong>.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # ------------------------------------------------
    # C. Main Content Area (Layout split: 70% Opportunities, 30% Watchlist)
    # ------------------------------------------------
    left_panel, right_panel = st.columns([7, 3])
    
    with left_panel:
        st.markdown('<div class="section-header">🔥 Top 10 Investment Opportunities</div>', unsafe_allow_html=True)
        
        # Grid layout for cards (2 columns)
        card_cols = st.columns(2)
        
        for idx, row in top_opp.iterrows():
            badge_class = get_badge_class(row['Recommendation_Final'])
            score_pct = row['Intelligence_Score_Pct']
            
            # Format expected return and risk score
            exp_return = row['Annual_Return']
            risk_score = row['Risk_Score']
            
            card_html = f"""
                <div class="stock-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                        <span style="font-size: 1.4rem; font-weight: 700; color: #FFFFFF;">{row['Symbol']}</span>
                        <span class="badge {badge_class}">{row['Recommendation_Final']}</span>
                    </div>
                    <div style="color: #CBD5E1; font-size: 0.8rem; text-transform: uppercase; margin-bottom: 12px; letter-spacing: 0.05em;">
                        {row['Sector']}
                    </div>
                    <div style="margin: 15px 0;">
                        <div style="display: flex; justify-content: space-between; font-size: 0.85rem; margin-bottom: 4px;">
                            <span style="color: #E2E8F0; font-weight: 600;">Intelligence Score</span>
                            <span style="font-weight: 700; color: #00E676;">{score_pct:.1f}%</span>
                        </div>
                        <div class="progress-container">
                            <div class="progress-bar" style="width: {score_pct}%;"></div>
                        </div>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 15px; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 12px;">
                        <div>
                            <div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase;">Expected Return</div>
                            <div style="font-size: 1.15rem; font-weight: 700; color: #00E676;">+{exp_return:.1%}</div>
                        </div>
                        <div>
                            <div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase;">Risk Score</div>
                            <div style="font-size: 1.15rem; font-weight: 700; color: #FFA000;">{risk_score:.1f}</div>
                        </div>
                    </div>
                    <div style="margin-top: 15px; font-size: 0.8rem; color: #CBD5E1;">
                        Conviction: <strong style="color: #FFFFFF;">{row['Conviction_Level']}</strong>
                    </div>
                </div>
            """
            
            with card_cols[idx % 2]:
                st.markdown(card_html, unsafe_allow_html=True)
                with st.expander("🔍 View AI Research & Allocation Fit"):
                    st.markdown(f"**Chief Analyst Assessment:**")
                    st.info(row['AI_Investment_Insight'])
                    st.markdown(f"**Portfolio Fit Assessment:**")
                    st.caption(f"Reason: {row['Reason']}")
                    st.markdown(f"**Investor Suitability:** {row['Investor_Type']} | **Portfolio Fit:** {row['Portfolio_Fit']}")
                st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)

    with right_panel:
        st.markdown('<div class="section-header">👀 Watchlist Candidates</div>', unsafe_allow_html=True)
        
        for idx, row in watchlist.iterrows():
            badge_class = get_badge_class(row['Recommendation_Final'])
            exp_return = row['Annual_Return']
            
            watchlist_html = f"""
                <div class="watchlist-card">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                        <div>
                            <div style="font-weight: 700; font-size: 1.15rem; color: #FFFFFF;">{row['Symbol']}</div>
                            <div style="font-size: 0.75rem; color: #CBD5E1; margin-top: 2px;">{row['Sector']}</div>
                        </div>
                        <div style="text-align: right;">
                            <span class="badge {badge_class}" style="font-size: 0.65rem; padding: 2px 8px;">{row['Recommendation_Final']}</span>
                            <div style="font-size: 0.95rem; color: #00E676; font-weight: 700; margin-top: 6px;">+{exp_return:.1%}</div>
                        </div>
                    </div>
                </div>
            """
            st.markdown(watchlist_html, unsafe_allow_html=True)
            with st.expander(f"Analysis for {row['Symbol']}"):
                st.markdown(f"**Watchlist Reasoning:**")
                st.caption(row['AI_Investment_Insight'])
                st.markdown(f"**Risk Score:** {row['Risk_Score']:.1f} | **Conviction:** {row['Conviction_Level']}")
            st.markdown("<div style='margin-bottom: 5px;'></div>", unsafe_allow_html=True)

    # ------------------------------------------------
    # D. Command Center Market Analytics
    # ------------------------------------------------
    st.markdown("---")
    st.markdown('<div class="section-header">📈 Command Center Market Analytics</div>', unsafe_allow_html=True)
    
    analytics_tab1, analytics_tab2 = st.tabs(["🎯 Opportunity & Recommendation Distribution", "📊 Sector Rotation & Leadership"])
    
    with analytics_tab1:
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            # Opportunity Density Plot
            fig1 = px.histogram(
                master,
                x="Intelligence_Score_Pct",
                nbins=15,
                title="Opportunity Density Distribution (All Stocks)",
                labels={"Intelligence_Score_Pct": "Intelligence Score (%)"},
                color_discrete_sequence=["#00B0FF"]
            )
            fig1.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                title_font_size=16,
                xaxis=dict(
                    showgrid=False, 
                    tickfont=dict(size=12, color="#CBD5E1"),
                    title=dict(font=dict(size=13, color="#E2E8F0"))
                ),
                yaxis=dict(
                    showgrid=True, 
                    gridcolor="rgba(255,255,255,0.08)",
                    tickfont=dict(size=12, color="#CBD5E1"),
                    title=dict(font=dict(size=13, color="#E2E8F0"))
                ),
                bargap=0.08,
                height=380,
                margin=dict(l=10, r=10, t=50, b=10)
            )
            fig1.update_traces(
                hovertemplate="<b>Score Range: %{x}%</b><br>Count: %{y}<extra></extra>"
            )
            st.plotly_chart(fig1, use_container_width=True)
            
        with col_chart2:
            # Recommendation Count Plot
            rec_counts = master["Recommendation_Final"].value_counts().reset_index()
            rec_counts.columns = ["Recommendation", "Count"]
            
            # Map colors
            color_map = {
                "Strong Buy": "#00E676",
                "Buy": "#00B0FF",
                "Hold": "#FFA000",
                "Reduce": "#E91E63",
                "Avoid": "#F44336"
            }
            
            fig2 = px.bar(
                rec_counts,
                x="Recommendation",
                y="Count",
                title="System Recommendation Breakdown",
                labels={"Count": "Number of Stocks"},
                color="Recommendation",
                color_discrete_map=color_map
            )
            fig2.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                title_font_size=16,
                xaxis=dict(
                    showgrid=False,
                    tickfont=dict(size=12, color="#CBD5E1"),
                    title=dict(font=dict(size=13, color="#E2E8F0"))
                ),
                yaxis=dict(
                    showgrid=True,
                    gridcolor="rgba(255,255,255,0.08)",
                    tickfont=dict(size=12, color="#CBD5E1"),
                    title=dict(font=dict(size=13, color="#E2E8F0"))
                ),
                showlegend=False,
                height=380,
                margin=dict(l=10, r=10, t=50, b=10)
            )
            fig2.update_traces(
                hovertemplate="<b>Recommendation: %{x}</b><br>Stocks: %{y}<extra></extra>"
            )
            st.plotly_chart(fig2, use_container_width=True)
            
    with analytics_tab2:
        col_chart3, col_chart4 = st.columns(2)
        
        with col_chart3:
            # Sector Leaderboard Bar Chart
            sector_avg = master.groupby("Sector")["Intelligence_Score_Pct"].mean().reset_index()
            sector_avg = sector_avg.sort_values(by="Intelligence_Score_Pct", ascending=True)
            
            fig3 = px.bar(
                sector_avg,
                y="Sector",
                x="Intelligence_Score_Pct",
                orientation="h",
                title="Sector Leadership Leaderboard (Avg Intelligence Score)",
                labels={"Intelligence_Score_Pct": "Avg Score (%)"},
                color="Intelligence_Score_Pct",
                color_continuous_scale=["#005F73", "#00E676"]  # Vibrant dark teal/blue to neon green
            )
            fig3.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                title_font_size=16,
                coloraxis_showscale=False,
                xaxis=dict(
                    showgrid=True,
                    gridcolor="rgba(255,255,255,0.08)",
                    tickfont=dict(size=12, color="#CBD5E1"),
                    title=dict(font=dict(size=13, color="#E2E8F0"))
                ),
                yaxis=dict(
                    showgrid=False,
                    title=None,  # Removes redundant 'Sector' label to give names more width
                    tickfont=dict(size=12, color="#CBD5E1")
                ),
                height=380,
                margin=dict(l=10, r=10, t=50, b=10)
            )
            fig3.update_traces(
                hovertemplate="<b>Sector: %{y}</b><br>Avg Score: %{x:.1f}%<extra></extra>"
            )
            st.plotly_chart(fig3, use_container_width=True)
            
        with col_chart4:
            # Sector Bubble / Treemap representation
            sector_counts = master["Sector"].value_counts().reset_index()
            sector_counts.columns = ["Sector", "Count"]
            
            fig4 = px.treemap(
                sector_counts,
                path=["Sector"],
                values="Count",
                title="Sector Ingestion Map (Portfolio Concentration)",
                color="Count",
                color_continuous_scale=["#0A192F", "#00B0FF"]  # Sleek dark navy to neon blue
            )
            fig4.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                title_font_size=16,
                coloraxis_showscale=False,
                height=380,
                margin=dict(l=0, r=0, t=50, b=0)
            )
            fig4.update_traces(
                textinfo="label+value",
                textfont=dict(size=13, color="#FFFFFF", family="Outfit"),  # Clear, large text labels
                marker=dict(line=dict(width=1.5, color="rgba(255, 255, 255, 0.15)")),
                hovertemplate="<b>Sector: %{label}</b><br>Concentration: %{value} Stocks<extra></extra>"
            )
            st.plotly_chart(fig4, use_container_width=True)


# Helper function to get badge class based on recommendation
def get_badge_class(rec):
    rec_clean = str(rec).lower().strip()
    if "strong buy" in rec_clean:
        return "badge-strong-buy"
    elif "buy" in rec_clean:
        return "badge-buy"
    elif "hold" in rec_clean:
        return "badge-hold"
    elif "reduce" in rec_clean:
        return "badge-reduce"
    elif "sell" in rec_clean or "avoid" in rec_clean:
        return "badge-avoid"
    else:
        return "badge-avoid"

def format_sector_name(sector):
    if not isinstance(sector, str):
        return "N/A"
    if sector.upper() == "IT":
        return "IT"
    return sector.title()

def format_risk_category(risk):
    if not isinstance(risk, str):
        return "Medium Risk"
    r = risk.lower().strip()
    if r == "low":
        return "Low Risk"
    if r in ["moderate", "medium"]:
        return "Medium Risk"
    if r in ["high", "very high"]:
        return "High Risk"
    return f"{risk} Risk"

# ----------------------------------------------------
# 4b. Recommendation Center Workstation Functions
# ----------------------------------------------------

def filter_data(df, search, sector, recommendation, conviction, risk_cat, regime):
    filtered = df.copy()
    if search:
        filtered = filtered[filtered["Symbol"].str.contains(search, case=False, na=False)]
    if sector and sector != "All Sectors":
        filtered = filtered[filtered["Sector"] == sector]
    if recommendation and recommendation != "All":
        filtered = filtered[filtered["Recommendation_Final"] == recommendation]
    if conviction and conviction != "All":
        filtered = filtered[filtered["Conviction_Level"] == conviction]
    if risk_cat and risk_cat != "All":
        risk_col = "Risk_Category" if "Risk_Category" in filtered.columns else ("Risk_Category_risk" if "Risk_Category_risk" in filtered.columns else None)
        if risk_col:
            if risk_cat == "Low Risk":
                filtered = filtered[filtered[risk_col] == "Low"]
            elif risk_cat == "Medium Risk":
                filtered = filtered[filtered[risk_col] == "Moderate"]
            elif risk_cat == "High Risk":
                filtered = filtered[filtered[risk_col].isin(["High", "Very High"])]
    if regime and regime != "All":
        filtered = filtered[filtered["market_regime"] == regime]
    return filtered

def display_card(row):
    badge_class = get_badge_class(row['Recommendation_Final'])
    score_pct = row['Intelligence_Score_Pct']
    exp_return = row['Annual_Return']
    risk_score = row['Risk_Score']
    up_prob = row.get('Up_Probability', 0.5) * 100
    
    # Get percentile
    percentile = row.get('Intelligence_Percentile', row.get('Score_Percentile', 0.5))
    if percentile <= 1.0:
        percentile = percentile * 100
        
    # Get trend direction / evolution
    evolution = row.get('trend_direction', row.get('evolution_category', 'Stable'))
    evo_icon = "🟢" if "improving" in str(evolution).lower() else ("🔴" if "deteriorating" in str(evolution).lower() else "🟡")
    
    # Risk Category description mapping
    risk_cat_formatted = format_risk_category(row.get('Risk_Category', 'Moderate'))
    
    # Sector Title Casing
    sector_formatted = format_sector_name(row['Sector'])
    
    card_html = f"""<div class="stock-card">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
<span style="font-size: 1.4rem; font-weight: 700; color: #FFFFFF;">{row['Symbol']}</span>
<span class="badge {badge_class}">{row['Recommendation_Final']}</span>
</div>
<div style="color: #CBD5E1; font-size: 0.8rem; text-transform: uppercase; margin-bottom: 12px; letter-spacing: 0.05em;">
{sector_formatted}
</div>
<div style="margin: 15px 0;">
<div style="display: flex; justify-content: space-between; font-size: 0.85rem; margin-bottom: 4px;">
<span style="color: #E2E8F0; font-weight: 600;">Intelligence Score</span>
<span style="font-weight: 700; color: #00E676;">{score_pct:.1f}% <span style="font-size:0.75rem; color:#CBD5E1;">({percentile:.0f}th pct)</span></span>
</div>
<div class="progress-container">
<div class="progress-bar" style="width: {score_pct}%;"></div>
</div>
</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 15px; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 12px;">
<div>
<div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.02em;">Expected Return</div>
<div style="font-size: 1.15rem; font-weight: 700; color: #00E676;">+{exp_return:.1%}</div>
</div>
<div>
<div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.02em;">Risk Score</div>
<div style="font-size: 1.15rem; font-weight: 700; color: #FFA000;">{risk_score:.1f}</div>
</div>
</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 10px; padding-top: 8px;">
<div>
<div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.02em;">Up Probability</div>
<div style="font-size: 1.15rem; font-weight: 700; color: #00B0FF;">{up_prob:.1f}%</div>
</div>
<div>
<div style="font-size: 0.75rem; color: #CBD5E1; text-transform: uppercase; letter-spacing: 0.02em;">Market Regime</div>
<div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF;">{row['market_regime']}</div>
</div>
</div>
<div style="margin-top: 12px; display: flex; justify-content: space-between; font-size: 0.8rem; color: #CBD5E1; border-top: 1px solid rgba(255,255,255,0.04); padding-top: 8px;">
<div>Conviction: <strong style="color: #FFFFFF;">{row['Conviction_Level']}</strong></div>
<div>Evolution: <strong style="color: #FFFFFF;">{evo_icon} {evolution}</strong></div>
</div>
<div style="margin-top: 8px; display: flex; justify-content: space-between; font-size: 0.8rem; color: #CBD5E1; border-top: 1px solid rgba(255,255,255,0.04); padding-top: 8px;">
<div>Suitability: <strong style="color: #FFFFFF;">{row.get('Investor_Type', 'All')}</strong></div>
<div>Portfolio Fit: <strong style="color: #FFFFFF;">{row.get('Portfolio_Fit', 'Neutral')}</strong></div>
</div>
<div style="margin-top: 8px; font-size: 0.8rem; color: #CBD5E1;">
Fit Reason: <span style="color: #FFFFFF;">{row.get('Reason', 'Aligned with allocation constraints')}</span>
</div>
<div style="margin-top: 12px; border-top: 1px solid rgba(255,255,255,0.04); padding-top: 8px; font-size: 0.82rem; line-height: 1.55; color: #E2E8F0; text-align: justify;">
<strong>AI Insight:</strong> {row['AI_Investment_Insight']}
</div>
</div>"""
    return card_html

def show_stock_details(symbol, df):
    stock_data = df[df["Symbol"] == symbol]
    if stock_data.empty:
        st.warning("Stock data not found.")
        return
        
    row = stock_data.iloc[0]
    badge_class = get_badge_class(row['Recommendation_Final'])
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(textwrap.dedent(f"""
            <div class="hud-card" style="min-height: 120px;">
                <div class="hud-title">AI Recommendation</div>
                <div class="hud-value"><span class="badge {badge_class}" style="font-size:1.1rem; padding:6px 16px;">{row['Recommendation_Final']}</span></div>
            </div>
        """), unsafe_allow_html=True)
        
    with col2:
        st.markdown(textwrap.dedent(f"""
            <div class="hud-card" style="min-height: 120px;">
                <div class="hud-title">Expected Annual Return</div>
                <div class="hud-value" style="color:#00E676;">+{row['Annual_Return']:.1%}</div>
            </div>
        """), unsafe_allow_html=True)
        
    with col3:
        risk_desc = format_risk_category(row.get('Risk_Category', 'Moderate'))
        st.markdown(textwrap.dedent(f"""
            <div class="hud-card" style="min-height: 120px;">
                <div class="hud-title">Risk Score & Category</div>
                <div class="hud-value" style="color:#FFA000;">{row['Risk_Score']:.1f} <span style="font-size:0.95rem; color:#CBD5E1;">({risk_desc})</span></div>
            </div>
        """), unsafe_allow_html=True)

    tab_ctx, tab_evo, tab_anom, tab_insight = st.tabs([
        "🌐 Market & Momentum Context", 
        "🔄 Recommendation Evolution", 
        "🚨 Risk & Anomaly Audit", 
        "🧠 AI Chief Analyst Report"
    ])
    
    with tab_ctx:
        c1, c2, c3 = st.columns(3)
        c1.metric("Market Regime", row['market_regime'])
        c2.metric("Trend Score", f"{row.get('trend_score', 0):.0f} / 100")
        c3.metric("Momentum Score", f"{row.get('momentum_score', 0):.0f} / 100")
        
    with tab_evo:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Evolution Score", f"{row.get('evolution_score', 0):.1f}")
        c2.metric("Trend Direction", str(row.get('trend_direction', 'Stable')).upper())
        c3.metric("Upgrade Count", f"{row.get('upgrade_count', 0):.0f}")
        c4.metric("Downgrade Count", f"{row.get('downgrade_count', 0):.0f}")
        
    with tab_anom:
        c1, c2, c3 = st.columns(3)
        c1.metric("Anomaly Count", f"{row.get('anomaly_count', 0):.0f}")
        c2.metric("Average Severity", f"{row.get('avg_severity', 0):.1f} / 100")
        c3.metric("Risk Level", str(row.get('risk_level', 'Low')).upper())
        
    with tab_insight:
        st.markdown(f"### AI Analyst Insight for {symbol}")
        st.info(row['AI_Investment_Insight'])
        
        st.markdown("**Capital Allocation Fit details:**")
        st.caption(f"**Reason:** {row.get('Reason', 'No reason provided')}")
        st.markdown(f"**Investor Suitability:** {row.get('Investor_Type', 'All Investors')} | **Portfolio Fit:** {row.get('Portfolio_Fit', 'Neutral')}")

def show_leaderboards(df):
    st.markdown('<div class="section-header">🏆 Recommendation Leaderboards</div>', unsafe_allow_html=True)
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🥇 Top Opportunities", 
        "💰 Highest Expected Return", 
        "🎯 Highest Conviction", 
        "🛡️ Lowest Risk", 
        "📈 Improving Recommendations"
    ])
    
    col_config = {
        "Symbol": st.column_config.TextColumn("Symbol", help="Stock ticker symbol", width="medium"),
        "Recommendation_Final": st.column_config.TextColumn("Recommendation", help="AI Final Recommendation"),
        "Intelligence Score (%)": st.column_config.ProgressColumn(
            "Intelligence Score",
            help="AI Intelligence Score",
            format="%.1f%%",
            min_value=0.0,
            max_value=100.0,
        ),
        "Expected Return (%)": st.column_config.NumberColumn(
            "Expected Return",
            help="Expected Annual Return Forecast",
            format="+%.1f%%"
        ),
        "Percentile (%)": st.column_config.ProgressColumn(
            "Percentile Rank",
            help="Intelligence Score Percentile Rank",
            format="%.1f%%",
            min_value=0.0,
            max_value=100.0,
        ),
        "Risk_Score": st.column_config.NumberColumn(
            "Risk Score",
            help="Risk Score (0-100)",
            format="%.1f"
        ),
        "Sector": st.column_config.TextColumn("Sector")
    }
    
    with tab1:
        top_opps = df.sort_values(by="Intelligence_Score", ascending=False).head(10).copy()
        top_opps["Intelligence Score (%)"] = top_opps["Intelligence_Score_Pct"]
        top_opps["Expected Return (%)"] = top_opps["Annual_Return"] * 100
        top_opps["Sector"] = top_opps["Sector"].apply(format_sector_name)
        st.dataframe(
            top_opps[["Symbol", "Recommendation_Final", "Intelligence Score (%)", "Expected Return (%)", "Risk_Score", "Sector"]], 
            column_config=col_config,
            hide_index=True,
            use_container_width=True
        )
        
    with tab2:
        top_returns = df.sort_values(by="Annual_Return", ascending=False).head(10).copy()
        top_returns["Expected Return (%)"] = top_returns["Annual_Return"] * 100
        top_returns["Intelligence Score (%)"] = top_returns["Intelligence_Score_Pct"]
        top_returns["Sector"] = top_returns["Sector"].apply(format_sector_name)
        st.dataframe(
            top_returns[["Symbol", "Recommendation_Final", "Expected Return (%)", "Intelligence Score (%)", "Risk_Score", "Sector"]], 
            column_config=col_config,
            hide_index=True,
            use_container_width=True
        )
        
    with tab3:
        pct_col = "Intelligence_Percentile" if "Intelligence_Percentile" in df.columns else ("Score_Percentile" if "Score_Percentile" in df.columns else None)
        if pct_col:
            top_conv = df.sort_values(by=pct_col, ascending=False).head(10).copy()
            top_conv["Percentile (%)"] = top_conv[pct_col] * (100 if top_conv[pct_col].max() <= 1.0 else 1)
            top_conv["Intelligence Score (%)"] = top_conv["Intelligence_Score_Pct"]
            top_conv["Sector"] = top_conv["Sector"].apply(format_sector_name)
            st.dataframe(
                top_conv[["Symbol", "Recommendation_Final", "Conviction_Level", "Percentile (%)", "Intelligence Score (%)", "Sector"]], 
                column_config=col_config,
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("Percentile data not available.")
            
    with tab4:
        lowest_risk = df.sort_values(by="Risk_Score", ascending=True).head(10).copy()
        lowest_risk["Intelligence Score (%)"] = lowest_risk["Intelligence_Score_Pct"]
        lowest_risk["Expected Return (%)"] = lowest_risk["Annual_Return"] * 100
        lowest_risk["Sector"] = lowest_risk["Sector"].apply(format_sector_name)
        st.dataframe(
            lowest_risk[["Symbol", "Recommendation_Final", "Risk_Score", "Expected Return (%)", "Intelligence Score (%)", "Sector"]], 
            column_config=col_config,
            hide_index=True,
            use_container_width=True
        )
        
    with tab5:
        improving = df[df["trend_direction"].str.lower().str.strip() == "improving"].copy()
        if not improving.empty:
            improving["Intelligence Score (%)"] = improving["Intelligence_Score_Pct"]
            improving["Expected Return (%)"] = improving["Annual_Return"] * 100
            improving["Sector"] = improving["Sector"].apply(format_sector_name)
            st.dataframe(
                improving[["Symbol", "Recommendation_Final", "trend_direction", "Expected Return (%)", "Intelligence Score (%)", "Sector"]], 
                column_config=col_config,
                hide_index=True,
                use_container_width=True
            )
        else:
            st.info("No recommendations currently flagged as Improving in this dataset.")

def show_watchlist_candidates(watchlist_df):
    st.markdown('<div class="section-header">👀 Watchlist Candidates Workstation</div>', unsafe_allow_html=True)
    
    rec_col = "Recommendation_Final" if "Recommendation_Final" in watchlist_df.columns else "Recommendation"
    trend_col = "trend_direction" if "trend_direction" in watchlist_df.columns else ("Trend_Direction" if "Trend_Direction" in watchlist_df.columns else None)
    
    filtered_watchlist = watchlist_df.copy()
    if rec_col in filtered_watchlist.columns:
        filtered_watchlist = filtered_watchlist[filtered_watchlist[rec_col] != "Strong Buy"]
    if trend_col:
        filtered_watchlist = filtered_watchlist[filtered_watchlist[trend_col].str.lower().str.strip() == "improving"]
        
    if not filtered_watchlist.empty:
        filtered_watchlist["Intelligence Score (%)"] = filtered_watchlist["Intelligence_Score"] * (100 if filtered_watchlist["Intelligence_Score"].max() <= 1.0 else 1)
        filtered_watchlist["Expected Return (%)"] = filtered_watchlist["Annual_Return"] * 100
        filtered_watchlist["Sector"] = filtered_watchlist["Sector"].apply(format_sector_name)
        
        col_config = {
            "Symbol": st.column_config.TextColumn("Symbol", help="Stock ticker symbol"),
            "Recommendation_Final": st.column_config.TextColumn("Recommendation"),
            "Intelligence Score (%)": st.column_config.ProgressColumn(
                "Intelligence Score",
                help="AI Intelligence Score",
                format="%.1f%%",
                min_value=0.0,
                max_value=100.0,
            ),
            "Expected Return (%)": st.column_config.NumberColumn(
                "Expected Return",
                help="Expected Annual Return",
                format="+%.1f%%"
            ),
            "trend_direction": st.column_config.TextColumn("Trend Direction"),
            "Reason": st.column_config.TextColumn("Reason", width="large")
        }
        
        st.dataframe(
            filtered_watchlist[["Symbol", rec_col, "Intelligence Score (%)", trend_col, "Expected Return (%)", "Reason"]], 
            column_config=col_config,
            hide_index=True,
            use_container_width=True
        )
    else:
        st.info("No watchlist candidates matched the 'Improving & Not Strong Buy' filter.")

def show_analytics(df):
    st.markdown('<div class="section-header">📊 Recommendation Analytics Workspace</div>', unsafe_allow_html=True)
    
    # Copy and clean for plotting
    df_plot = df.copy()
    df_plot["Sector"] = df_plot["Sector"].apply(format_sector_name)
    
    col_a1, col_a2 = st.columns(2)
    
    with col_a1:
        rec_counts = df_plot["Recommendation_Final"].value_counts().reset_index()
        rec_counts.columns = ["Recommendation", "Count"]
        color_map = {
            "Strong Buy": "#00E676",
            "Buy": "#00B0FF",
            "Hold": "#FFA000",
            "Reduce": "#E91E63",
            "Sell": "#F44336"
        }
        fig_pie = px.pie(
            rec_counts,
            values="Count",
            names="Recommendation",
            title="Recommendation Share",
            color="Recommendation",
            color_discrete_map=color_map
        )
        fig_pie.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_size=15,
            height=320,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        fig_pie.update_traces(
            textinfo="percent+label",
            hovertemplate="<b>Recommendation: %{label}</b><br>Count: %{value}<extra></extra>"
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col_a2:
        sector_counts = df_plot["Sector"].value_counts().reset_index()
        sector_counts.columns = ["Sector", "Count"]
        fig_sec = px.bar(
            sector_counts,
            x="Sector",
            y="Count",
            title="Sectors Represented",
            color="Count",
            color_continuous_scale=["#0A192F", "#00B0FF"]
        )
        fig_sec.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_size=15,
            coloraxis_showscale=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickfont=dict(size=11, color="#CBD5E1")),
            height=320,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        fig_sec.update_traces(
            hovertemplate="<b>Sector: %{x}</b><br>Stocks: %{y}<extra></extra>"
        )
        st.plotly_chart(fig_sec, use_container_width=True)
        
    col_a3, col_a4 = st.columns(2)
    
    with col_a3:
        fig_hist = px.histogram(
            df_plot,
            x="Intelligence_Score_Pct",
            nbins=12,
            title="Intelligence Score Distribution",
            labels={"Intelligence_Score_Pct": "Score (%)"},
            color_discrete_sequence=["#00E676"]
        )
        fig_hist.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_size=15,
            xaxis=dict(showgrid=False, tickfont=dict(size=11, color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickfont=dict(size=11, color="#CBD5E1")),
            bargap=0.08,
            height=320,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        fig_hist.update_traces(
            hovertemplate="<b>Score Range: %{x}%</b><br>Count: %{y}<extra></extra>"
        )
        st.plotly_chart(fig_hist, use_container_width=True)
        
    with col_a4:
        reg_counts = df_plot["market_regime"].value_counts().reset_index()
        reg_counts.columns = ["Regime", "Count"]
        reg_colors = {
            "Bull": "#00E676",
            "Sideways": "#FFA000",
            "Bear": "#F44336"
        }
        fig_reg = px.bar(
            reg_counts,
            x="Regime",
            y="Count",
            title="Regime Allocation",
            color="Regime",
            color_discrete_map=reg_colors
        )
        fig_reg.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_size=15,
            xaxis=dict(showgrid=False, tickfont=dict(size=11, color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickfont=dict(size=11, color="#CBD5E1")),
            showlegend=False,
            height=320,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        fig_reg.update_traces(
            hovertemplate="<b>Regime: %{x}</b><br>Count: %{y}<extra></extra>"
        )
        st.plotly_chart(fig_reg, use_container_width=True)
        
    fig_scatter = px.scatter(
        df_plot,
        x="Risk_Score",
        y="Annual_Return",
        color="Recommendation_Final",
        size="Intelligence_Score_Pct",
        hover_name="Symbol",
        title="Risk vs Expected Return (Size = Intelligence Score)",
        labels={"Risk_Score": "Risk Score", "Annual_Return": "Expected Return"},
        color_discrete_map=color_map,
        size_max=18
    )
    fig_scatter.update_layout(
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        title_font_size=16,
        xaxis=dict(
            showgrid=True, 
            gridcolor="rgba(255,255,255,0.08)",
            tickfont=dict(size=11, color="#CBD5E1"),
            title=dict(font=dict(size=12, color="#E2E8F0"))
        ),
        yaxis=dict(
            showgrid=True, 
            gridcolor="rgba(255,255,255,0.08)",
            tickfont=dict(size=11, color="#CBD5E1"),
            title=dict(font=dict(size=12, color="#E2E8F0")),
            tickformat=".1%"
        ),
        height=420,
        margin=dict(l=10, r=10, t=50, b=10)
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

def show_recommendation_center():
    apply_custom_style()
    
    st.title("🎬 Recommendation Center")
    st.markdown("<p style='color: #CBD5E1; font-size: 1.1rem; margin-top: -10px;'>Discover AI-ranked investment opportunities based on expected return, risk, market trends, recommendation evolution, and anomaly intelligence.</p>", unsafe_allow_html=True)
    
    st.sidebar.header("🎛️ Smart Filters")
    search = st.sidebar.text_input("Stock Search (Symbol)", value="", placeholder="e.g. TCS, INFY")
    
    # Sector filter with Title Case mappings
    raw_sectors = sorted(master["Sector"].dropna().unique().tolist())
    sector_map = {format_sector_name(s): s for s in raw_sectors}
    available_sectors = ["All Sectors"] + list(sector_map.keys())
    selected_sector_label = st.sidebar.selectbox("Sector Filter", available_sectors, index=0)
    sector = sector_map.get(selected_sector_label, "All Sectors")
    
    # Recommendation filter mapped to standard labels
    available_recs = ["All", "Strong Buy", "Buy", "Hold", "Reduce", "Sell"]
    recommendation = st.sidebar.selectbox("Recommendation Filter", available_recs, index=0)
    
    # Conviction filter
    available_convs = ["All", "Very High Conviction", "High Conviction", "Moderate Conviction", "Watchlist"]
    conviction = st.sidebar.selectbox("Conviction Filter", available_convs, index=0)
    
    # Risk Category mapping for low/medium/high
    available_risks = ["All", "Low Risk", "Medium Risk", "High Risk"]
    risk_cat = st.sidebar.selectbox("Risk Category", available_risks, index=0)
    
    # Market Regime filter
    available_regimes = ["All", "Bull", "Bear", "Sideways"]
    regime = st.sidebar.selectbox("Market Regime Filter", available_regimes, index=0)
    
    filtered_df = filter_data(master, search, sector, recommendation, conviction, risk_cat, regime)
    
    st.markdown('<div class="section-header">📊 Recommendation Overview</div>', unsafe_allow_html=True)
    total_stocks = len(filtered_df)
    avg_score = filtered_df["Intelligence_Score_Pct"].mean() if total_stocks > 0 else 0.0
    strong_buy_cnt = len(filtered_df[filtered_df["Recommendation_Final"] == "Strong Buy"])
    buy_cnt = len(filtered_df[filtered_df["Recommendation_Final"] == "Buy"])
    avg_return = filtered_df["Annual_Return"].mean() if total_stocks > 0 else 0.0
    avg_risk = filtered_df["Risk_Score"].mean() if total_stocks > 0 else 0.0
    
    top_stock = "N/A"
    if total_stocks > 0:
        top_idx = filtered_df["Intelligence_Score_Pct"].idxmax()
        top_stock = filtered_df.loc[top_idx, "Symbol"]
        
    # Grid of aligned metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Stocks", f"{total_stocks}")
    col2.metric("Avg Intelligence Score", f"{avg_score:.1f}%")
    col3.metric("Avg Expected Return", f"+{avg_return:.1%}")
    col4.metric("Top Opportunity", f"{top_stock}")
    
    col5, col6, col7, col8 = st.columns(4)
    col5.metric("Strong Buy Count", f"{strong_buy_cnt}")
    col6.metric("Buy Count", f"{buy_cnt}")
    col7.metric("Avg Risk Score", f"{avg_risk:.1f}")
    # col8 left blank for grid alignment
    
    st.markdown('<div class="section-header">🔍 Deep-Dive Stock Intelligence Audit</div>', unsafe_allow_html=True)
    if total_stocks > 0:
        selected_symbol = st.selectbox("Select Stock for Detailed AI Audits", sorted(filtered_df["Symbol"].unique()))
        show_stock_details(selected_symbol, filtered_df)
    else:
        st.warning("No stocks match the current filter criteria for detailed audits.")
        
    st.markdown('<div class="section-header">🔥 Opportunity Cards</div>', unsafe_allow_html=True)
    if total_stocks > 0:
        card_cols = st.columns(2)
        cards_df = filtered_df.sort_values(by="Intelligence_Score", ascending=False).reset_index(drop=True)
        for idx, row in cards_df.iterrows():
            with card_cols[idx % 2]:
                st.markdown(display_card(row), unsafe_allow_html=True)
                st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
    else:
        st.info("No opportunity cards found matching the criteria.")
        
    if total_stocks > 0:
        show_leaderboards(filtered_df)
        
    show_watchlist_candidates(watchlist)
    
    if total_stocks > 0:
        show_analytics(filtered_df)
        
    st.markdown('<div class="section-header">📥 Export Workstation Data</div>', unsafe_allow_html=True)
    if total_stocks > 0:
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Filtered Recommendations (CSV)",
            data=csv_data,
            file_name="investiq_filtered_recommendations.csv",
            mime="text/csv",
            key="download-recommendations"
        )
    else:
        st.info("No recommendations to export.")


def show_roadmap_page(section_name, details):
    apply_custom_style()
    
    st.title(f"🛡️ Workstation: {section_name}")
    st.markdown(f"<p style='color: #CBD5E1; font-size: 1.1rem; margin-top: -10px;'>InvestIQ Roadmap Integration Layer</p>", unsafe_allow_html=True)
    
    st.markdown(f"""
        <div class="outlook-card" style="border-left-color: #00B0FF; margin-top: 20px;">
            <h3 style="color: #00B0FF; margin-top: 0;">🚧 System Integration Blueprint</h3>
            <p style="font-size: 1.1rem; color: #F1F5F9; line-height: 1.6;">
                The <strong>{section_name}</strong> workstation is scheduled for development and implementation under the next phase of the platform's roll-out.
            </p>
            <p style="font-size: 1.05rem; color: #CBD5E1; line-height: 1.6; margin-bottom: 0;">
                <strong>Core Capability:</strong> {details}
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.subheader("Expected Workstation Metrics Preview")
    col_pre1, col_pre2, col_pre3 = st.columns(3)
    
    with col_pre1:
        st.markdown("""
            <div class="hud-card">
                <div class="hud-title">Integration Status</div>
                <div class="hud-value" style="color: #00B0FF; font-size: 1.8rem;">ROADMAP</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_pre2:
        st.markdown("""
            <div class="hud-card">
                <div class="hud-title">Pipeline Connection</div>
                <div class="hud-value" style="color: #00E676; font-size: 1.8rem;">READY</div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_pre3:
        st.markdown("""
            <div class="hud-card">
                <div class="hud-title">Target Deployment</div>
                <div class="hud-value" style="color: #FFA000; font-size: 1.8rem;">PHASE 2</div>
            </div>
        """, unsafe_allow_html=True)
        
    st.markdown("""
        <div style="margin-top: 30px; background: rgba(22, 28, 46, 0.4); border: 1px dashed rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 40px; text-align: center; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
            <span style="font-size: 4rem;">🧩</span>
            <h4 style="margin-top: 15px; color: #FFFFFF; font-size: 1.25rem;">System Architecture Blueprint</h4>
            <p style="color: #CBD5E1; max-width: 650px; margin: 10px auto 0 auto; line-height: 1.6;">
                This module will ingest streaming predictions and anomalies, cross-referencing them with dynamic capital allocation models in real-time. Ingested features are mapped using SHAP values and backtested timelines.
            </p>
        </div>
    """, unsafe_allow_html=True)

# Helper functions to build callable wrappers without closure binding issues
def build_roadmap_page_callable(name, desc):
    def roadmap_page():
        show_roadmap_page(name, desc)
    roadmap_page.__name__ = f"page_{name.lower().replace(' ', '_')}"
    return roadmap_page

# ----------------------------------------------------
# 4c. Historical Intelligence Workstation Functions
# ----------------------------------------------------

@st.cache_data
def load_data():
    """Loads historical intelligence dataset."""
    df = pd.read_parquet("data/processed/historical_intelligence.parquet")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def get_stock_data(df, symbol):
    """Filters historical data for a specific stock, sorted chronologically."""
    return df[df["Symbol"] == symbol].sort_values("Date").reset_index(drop=True)

def show_overview(selected_df):
    """Renders high-level historical performance and signals KPI metrics."""
    latest_row = selected_df.iloc[-1]
    
    current_price = latest_row["Close"]
    regime = latest_row["market_regime"]
    trend_score = latest_row["trend_score"]
    momentum_score = latest_row["momentum_score"]
    signal = latest_row["investment_signal"]
    
    # Calculate returns over selected date range
    price_start = selected_df.iloc[0]["Close"]
    total_return = (current_price - price_start) / price_start if price_start != 0 else 0.0
    
    # Max drawdown over the selected period
    max_dd = selected_df["drawdown"].min()
    
    # Current volatility
    vol = latest_row["volatility_20"]
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Current Price", f"₹{current_price:,.2f}", f"{latest_row.get('return_1d', 0.0)*100:+.2f}% (1D)")
    
    regime_color_emoji = "🟢" if regime == "Bull" else ("🟡" if regime == "Sideways" else "🔴")
    col2.metric("Current Regime", f"{regime_color_emoji} {regime}")
    col3.metric("Trend Score", f"{trend_score:.0f} / 100", help="Normalized rating of long-term price action trend quality.")
    col4.metric("Momentum Score", f"{momentum_score:.0f} / 100", help="Rating of short-term velocity and strength of price movement.")
    
    col5, col6, col7, col8 = st.columns(4)
    sig_clean = signal.replace("Avoid", "Sell")
    col5.metric("Investment Signal", sig_clean)
    col6.metric("Total Return (Selected Period)", f"{total_return*100:+.2f}%")
    col7.metric("Maximum Drawdown", f"{max_dd*100:.2f}%")
    col8.metric("Current Volatility (20D)", f"{vol*100:.2f}%")

def show_price_intelligence(selected_df):
    """Renders interactive Price Intelligence charts in tabs."""
    tab_p1, tab_p2, tab_p3 = st.tabs(["📈 Close Price Trend", "📊 Price vs EMAs", "⚡ Price vs VWAP"])
    
    with tab_p1:
        fig = px.line(selected_df, x="Date", y="Close", title="Historical Price Trend (Close)", labels={"Close": "Price (₹)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00B0FF", width=2))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_p2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["Close"], mode="lines", name="Close", line=dict(color="#00B0FF", width=1.5)))
        fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["ema20"], mode="lines", name="EMA 20", line=dict(color="#00E676", width=1.2, dash="dash")))
        fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["ema50"], mode="lines", name="EMA 50", line=dict(color="#FFA000", width=1.2, dash="dot")))
        fig.update_layout(
            title="Price vs Exponential Moving Averages",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_p3:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["Close"], mode="lines", name="Close", line=dict(color="#00B0FF", width=1.5)))
        fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["VWAP"], mode="lines", name="VWAP", line=dict(color="#E91E63", width=1.5)))
        fig.update_layout(
            title="Price vs Volume Weighted Average Price (VWAP)",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        st.plotly_chart(fig, use_container_width=True)

def show_return_intelligence(selected_df):
    """Renders interactive Return Intelligence charts in tabs."""
    tab_r1, tab_r2, tab_r3, tab_r4 = st.tabs(["📈 Cumulative", "⏱️ 90-Day Return", "⏳ 180-Day Return", "📊 Sharpe Ratio"])
    
    with tab_r1:
        df_disp = selected_df.copy()
        df_disp["cum_ret_pct"] = df_disp["cumulative_return"] * 100
        fig = px.area(df_disp, x="Date", y="cum_ret_pct", title="Cumulative Return", labels={"cum_ret_pct": "Return (%)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00E676", width=2), fillcolor="rgba(0, 230, 118, 0.15)")
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_r2:
        df_disp = selected_df.copy()
        df_disp["return_90d_pct"] = df_disp["return_90d"] * 100
        fig = px.line(df_disp, x="Date", y="return_90d_pct", title="90-Day Rolling Return", labels={"return_90d_pct": "Return (%)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00B0FF", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_r3:
        df_disp = selected_df.copy()
        df_disp["return_180d_pct"] = df_disp["return_180d"] * 100
        fig = px.line(df_disp, x="Date", y="return_180d_pct", title="180-Day Rolling Return", labels={"return_180d_pct": "Return (%)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#FFA000", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_r4:
        fig = px.line(selected_df, x="Date", y="rolling_sharpe_60", title="Rolling 60-Day Sharpe Ratio", labels={"rolling_sharpe_60": "Sharpe Ratio"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#E91E63", width=1.5))
        st.plotly_chart(fig, use_container_width=True)

def show_risk_intelligence(selected_df):
    """Renders interactive Risk Intelligence charts in tabs."""
    tab_k1, tab_k2, tab_k3 = st.tabs(["⚡ Volatility", "🛡️ Risk Score", "🥇 Alpha Score"])
    
    with tab_k1:
        df_disp = selected_df.copy()
        df_disp["volatility_20_pct"] = df_disp["volatility_20"] * 100
        fig = px.line(df_disp, x="Date", y="volatility_20_pct", title="20-Day Rolling Volatility", labels={"volatility_20_pct": "Volatility (%)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#FF3D00", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_k2:
        fig = px.line(selected_df, x="Date", y="risk_score_dynamic", title="Dynamic Risk Score Evolution", labels={"risk_score_dynamic": "Risk Score (0-100)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#FFA000", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_k3:
        df_disp = selected_df.copy()
        df_disp["alpha_20d_pct"] = df_disp["alpha_20d"] * 100
        fig = px.line(df_disp, x="Date", y="alpha_20d_pct", title="20-Day Rolling Alpha vs Nifty", labels={"alpha_20d_pct": "Alpha (%)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00E676", width=1.5))
        st.plotly_chart(fig, use_container_width=True)

def show_regime_intelligence(selected_df):
    """Renders interactive Regime Timeline and Pie charts in tabs."""
    tab_rg1, tab_rg2 = st.tabs(["📅 Regime Timeline", "🥧 Regime Distribution"])
    
    with tab_rg1:
        fig = go.Figure()
        
        # Base price line
        fig.add_trace(go.Scatter(
            x=selected_df["Date"],
            y=selected_df["Close"],
            mode="lines",
            line=dict(color="rgba(255,255,255,0.2)", width=1.5),
            name="Price Journey",
            showlegend=False
        ))
        
        # Colored overlay points for regime
        colors = {"Bull": "#00E676", "Sideways": "#FFA000", "Bear": "#FF3D00"}
        for regime, color in colors.items():
            regime_df = selected_df[selected_df["market_regime"] == regime]
            if not regime_df.empty:
                fig.add_trace(go.Scatter(
                    x=regime_df["Date"],
                    y=regime_df["Close"],
                    mode="markers",
                    marker=dict(color=color, size=4),
                    name=regime
                ))
                
        fig.update_layout(
            title="Market Regime Timeline overlay on Close Price",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=60),
            height=350,
            legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_rg2:
        regime_counts = selected_df["market_regime"].value_counts().reset_index()
        regime_counts.columns = ["Regime", "Days"]
        colors_map = {"Bull": "#00E676", "Sideways": "#FFA000", "Bear": "#FF3D00"}
        
        fig = px.pie(
            regime_counts,
            values="Days",
            names="Regime",
            title="Market Regime Distribution",
            color="Regime",
            color_discrete_map=colors_map
        )
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(textinfo="percent+label", hovertemplate="<b>Regime: %{label}</b><br>Days: %{value}<extra></extra>")
        st.plotly_chart(fig, use_container_width=True)

def show_trend_momentum_intelligence(selected_df):
    """Renders interactive Trend, Momentum, and Signal charts."""
    tab_t1, tab_t2, tab_t3 = st.tabs(["📈 Trend Score Through Time", "⚡ Momentum Score Through Time", "🚦 Investment Signal Timeline"])
    
    with tab_t1:
        fig = px.line(selected_df, x="Date", y="trend_score", title="Trend Score Evolution", labels={"trend_score": "Trend Score (0-100)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00E676", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_t2:
        fig = px.line(selected_df, x="Date", y="momentum_score", title="Momentum Score Evolution", labels={"momentum_score": "Momentum Score (0-100)"})
        fig.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=350
        )
        fig.update_traces(line=dict(color="#00B0FF", width=1.5))
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_t3:
        fig = go.Figure()
        
        # Base price line
        fig.add_trace(go.Scatter(
            x=selected_df["Date"],
            y=selected_df["Close"],
            mode="lines",
            line=dict(color="rgba(255,255,255,0.2)", width=1.5),
            name="Price Journey",
            showlegend=False
        ))
        
        # Overlay points colored by signal
        colors_map = {
            "Strong Buy": "#00E676",
            "Buy": "#00B0FF",
            "Hold": "#FFA000",
            "Avoid": "#FF3D00"
        }
        for signal_val, color in colors_map.items():
            sig_df = selected_df[selected_df["investment_signal"] == signal_val]
            if not sig_df.empty:
                label_name = "Sell / Avoid" if signal_val == "Avoid" else signal_val
                fig.add_trace(go.Scatter(
                    x=sig_df["Date"],
                    y=sig_df["Close"],
                    mode="markers",
                    marker=dict(color=color, size=4),
                    name=label_name
                ))
                
        fig.update_layout(
            title="Investment Signal Timeline overlay on Close Price",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=60),
            height=350,
            legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)

def show_performance_diagnostics(selected_df):
    """Renders drawdown, volume, outperformance and technical charts in tabs."""
    tab_diag1, tab_diag2, tab_diag3, tab_diag4 = st.tabs([
        "🩸 Drawdowns", 
        "🔊 Volume Intelligence", 
        "💪 Market Relative Strength", 
        "📐 Technical Indicators"
    ])
    
    with tab_diag1:
        df_disp = selected_df.copy()
        df_disp["drawdown_pct"] = df_disp["drawdown"] * 100
        df_disp["max_drawdown_252_pct"] = df_disp["max_drawdown_252"] * 100
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_disp["Date"], 
            y=df_disp["drawdown_pct"], 
            mode="lines", 
            name="Daily Drawdown", 
            line=dict(color="#FF3D00", width=1),
            fill="tozeroy",
            fillcolor="rgba(255, 61, 0, 0.1)"
        ))
        fig.add_trace(go.Scatter(
            x=df_disp["Date"], 
            y=df_disp["max_drawdown_252_pct"], 
            mode="lines", 
            name="Max Drawdown (252D)", 
            line=dict(color="#E91E63", width=1.5, dash="dash")
        ))
        fig.update_layout(
            title="Drawdown & Max Drawdown Timeline",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=380
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_diag2:
        col_vol1, col_vol2 = st.columns(2)
        
        with col_vol1:
            colors_map = {"Low": "#E2E8F0", "Normal": "#00B0FF", "High": "#00E676"}
            fig = px.bar(
                selected_df,
                x="Date",
                y="volume_ratio",
                color="volume_trend",
                color_discrete_map=colors_map,
                title="Volume Ratio (Volume / Volume MA20)",
                labels={"volume_ratio": "Volume Ratio", "volume_trend": "Volume Trend"}
            )
            fig.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
                margin=dict(l=10, r=10, t=40, b=60),
                height=350,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig, use_container_width=True)
            
        with col_vol2:
            fig = px.line(
                selected_df,
                x="Date",
                y="volume_growth",
                title="Volume Growth (1-day Change)",
                labels={"volume_growth": "Growth Rate"}
            )
            fig.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
                margin=dict(l=10, r=10, t=40, b=10),
                height=350
            )
            fig.update_traces(line=dict(color="#FFA000", width=1.2))
            st.plotly_chart(fig, use_container_width=True)
            
    with tab_diag3:
        df_disp = selected_df.copy()
        df_disp["alpha_20d_pct"] = df_disp["alpha_20d"] * 100
        
        fig = go.Figure()
        
        # Alpha line
        fig.add_trace(go.Scatter(
            x=df_disp["Date"],
            y=df_disp["alpha_20d_pct"],
            mode="lines",
            name="Alpha (20D)",
            line=dict(color="#00B0FF", width=1.5)
        ))
        
        # Overlay outperformance
        outperform_df = df_disp[df_disp["outperforming_market"] == True]
        if not outperform_df.empty:
            fig.add_trace(go.Scatter(
                x=outperform_df["Date"],
                y=outperform_df["alpha_20d_pct"],
                mode="markers",
                name="Outperforming Market",
                marker=dict(color="#00E676", size=4)
            ))
            
        fig.update_layout(
            title="Alpha Evolution & Outperformance Periods",
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=60),
            height=380,
            legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with tab_diag4:
        col_rsi, col_macd = st.columns(2)
        
        with col_rsi:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["rsi"], mode="lines", name="RSI", line=dict(color="#FFA000", width=1.5)))
            fig.add_hline(y=70, line_dash="dash", line_color="#FF3D00", annotation_text="Overbought (70)")
            fig.add_hline(y=30, line_dash="dash", line_color="#00E676", annotation_text="Oversold (30)")
            
            fig.update_layout(
                title="Relative Strength Index (RSI)",
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", range=[0, 100]),
                margin=dict(l=10, r=10, t=40, b=10),
                height=350
            )
            st.plotly_chart(fig, use_container_width=True)
            
        with col_macd:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["macd"], mode="lines", name="MACD", line=dict(color="#00B0FF", width=1.2)))
            fig.add_trace(go.Scatter(x=selected_df["Date"], y=selected_df["macd_signal"], mode="lines", name="Signal", line=dict(color="#FFA000", width=1.2, dash="dot")))
            
            macd_hist = selected_df["macd"] - selected_df["macd_signal"]
            colors = ["#00E676" if val >= 0 else "#FF3D00" for val in macd_hist]
            fig.add_trace(go.Bar(x=selected_df["Date"], y=macd_hist, name="Hist", marker_color=colors, opacity=0.5))
            
            fig.update_layout(
                title="Moving Average Convergence Divergence (MACD)",
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
                margin=dict(l=10, r=10, t=40, b=60),
                height=350,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig, use_container_width=True)

def show_ai_report(selected_df, selected_symbol):
    """Generates and renders the AI Historical Intelligence Report and handles CSV export."""
    non_empty_summaries = selected_df[selected_df["intelligence_summary"] != ""]["intelligence_summary"]
    latest_summary = non_empty_summaries.iloc[-1] if not non_empty_summaries.empty else "Aggregating historical signals..."
    
    # Calculate statistics
    bull_days = (selected_df["market_regime"] == "Bull").sum()
    total_days = len(selected_df)
    bull_pct = (bull_days / total_days) * 100 if total_days > 0 else 0.0
    
    if total_days >= 126:
        latest_vol = selected_df["volatility_20"].iloc[-20:].mean()
        past_vol = selected_df["volatility_20"].iloc[-146:-126].mean()
    else:
        latest_vol = selected_df["volatility_20"].iloc[-1]
        past_vol = selected_df["volatility_20"].iloc[0]
        
    vol_change_pct = ((latest_vol - past_vol) / past_vol) * 100 if past_vol != 0 else 0.0
    vol_dir = "declined" if vol_change_pct < 0 else "increased"
    
    latest_momentum = selected_df["momentum_score"].iloc[-1]
    avg_momentum = selected_df["momentum_score"].mean()
    momentum_status = "positive and above" if latest_momentum >= avg_momentum else "softening and below"
    
    latest_dd = selected_df["drawdown"].iloc[-1] * 100
    avg_dd = selected_df["drawdown"].mean() * 100
    dd_status = "remains mild compared to" if latest_dd >= avg_dd else "is currently deeper than"
    
    outperform_days = selected_df["outperforming_market"].sum()
    outperform_pct = (outperform_days / total_days) * 100 if total_days > 0 else 0.0
    
    regime_counts = selected_df["market_regime"].value_counts()
    bull_days_total = regime_counts.get("Bull", 0)
    bear_days_total = regime_counts.get("Bear", 0)
    sideways_days_total = regime_counts.get("Sideways", 0)
    
    latest_perf_score = selected_df["Historical_Performance_Score"].iloc[-1]
    
    st.markdown(f"""<div class="outlook-card" style="border-left: 5px solid #00E676;">
<h3 style="color: #00E676; margin-top: 0; font-size: 1.35rem;">🧠 Institutional AI Historical Analyst</h3>

<p style="font-size: 1.1rem; line-height: 1.6; color: #F1F5F9; font-weight: 600;">
Latest Intelligence Summary: <span style="color: #00B0FF;">{latest_summary}</span>
</p>

<div style="margin: 20px 0; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 15px;">
<p style="font-size: 1.05rem; line-height: 1.7; color: #E2E8F0; margin-bottom: 8px;">
📈 <strong>Trend Analysis:</strong> {selected_symbol} has remained in a bullish regime for <strong>{bull_pct:.1f}%</strong> of the observed period.
</p>
<p style="font-size: 1.05rem; line-height: 1.7; color: #E2E8F0; margin-bottom: 8px;">
🛡️ <strong>Risk Analysis:</strong> Volatility has <strong>{vol_dir} by {abs(vol_change_pct):.1f}%</strong> over the last six months (comparing recent 20 days against the 6-month historical baseline).
</p>
<p style="font-size: 1.05rem; line-height: 1.7; color: #E2E8F0; margin-bottom: 8px;">
⚡ <strong>Momentum Analysis:</strong> Momentum remains <strong>{momentum_status}</strong> its long-term average (Current Score: <strong>{latest_momentum:.0f}</strong> vs Average: <strong>{avg_momentum:.1f}</strong>).
</p>
<p style="font-size: 1.05rem; line-height: 1.7; color: #E2E8F0; margin-bottom: 8px;">
🩸 <strong>Drawdown Analysis:</strong> Current drawdown of <strong>{latest_dd:.2f}%</strong> {dd_status} the historical average drawdown of <strong>{avg_dd:.2f}%</strong> across this period.
</p>
<p style="font-size: 1.05rem; line-height: 1.7; color: #E2E8F0; margin-bottom: 0;">
💪 <strong>Market Relative Analysis:</strong> {selected_symbol} outperformed the broader market during <strong>{outperform_pct:.1f}%</strong> of observations.
</p>
</div>

<div style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 15px; margin-top: 25px; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 20px; text-align: center;">
<div>
<div style="font-size: 0.8rem; color: #CBD5E1; text-transform: uppercase;">Historical Performance Score</div>
<div style="font-size: 1.55rem; font-weight: 700; color: #00E676; margin-top: 5px;">{latest_perf_score:.1f} <span style="font-size: 0.9rem; color: #CBD5E1;">/ 100</span></div>
</div>
<div>
<div style="font-size: 0.8rem; color: #CBD5E1; text-transform: uppercase;">Market Regime Days</div>
<div style="font-size: 1.15rem; font-weight: 600; color: #FFFFFF; margin-top: 5px;">
🟢 Bull: {bull_days_total}<br>
🟡 Side: {sideways_days_total}<br>
🔴 Bear: {bear_days_total}
</div>
</div>
<div>
<div style="font-size: 0.8rem; color: #CBD5E1; text-transform: uppercase;">Outperformance Days</div>
<div style="font-size: 1.55rem; font-weight: 700; color: #00B0FF; margin-top: 5px;">{outperform_days} / {total_days}</div>
</div>
<div>
<div style="font-size: 0.8rem; color: #CBD5E1; text-transform: uppercase;">Outperformance Ratio</div>
<div style="font-size: 1.55rem; font-weight: 700; color: #FFA000; margin-top: 5px;">{outperform_pct:.1f}%</div>
</div>
</div>
</div>""", unsafe_allow_html=True)
    
    # Export Features
    st.markdown("### 📥 Export Workstation Data")
    csv_data = selected_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label=f"Download {selected_symbol} Historical Dataset (CSV)",
        data=csv_data,
        file_name=f"investiq_historical_{selected_symbol.lower()}.csv",
        mime="text/csv",
        key=f"download-historical-{selected_symbol.lower()}"
    )

def show_historical_intelligence():
    """Main rendering entrypoint for the Historical Intelligence Workstation page."""
    apply_custom_style()
    
    st.title("📈 Historical Intelligence Workstation")
    st.markdown("<p style='color: #CBD5E1; font-size: 1.1rem; margin-top: -10px;'>Analyze historical performance, risk, drawdowns, market regimes, and trend evolution through a unified multi-dimensional research console.</p>", unsafe_allow_html=True)
    
    # Load historical database
    try:
        hist_df = load_data()
    except Exception as e:
        st.error(f"Error loading historical intelligence data: {e}")
        st.info("Ensure the historical_intelligence.parquet file is located under data/processed/")
        st.stop()
        
    # Unique stock symbol list mapping for search selector
    mapping = hist_df[['Symbol', 'Company Name', 'Industry']].drop_duplicates().sort_values("Symbol")
    
    st.sidebar.header("🎛️ Workstation Controls")
    
    options = [f"{row['Symbol']} - {row['Company Name']} ({row['Industry']})" for _, row in mapping.iterrows()]
    selected_option = st.sidebar.selectbox("Select Asset to Analyze", options)
    
    selected_symbol = selected_option.split(" - ")[0]
    
    # Extract chronological data for the selected stock
    stock_df = get_stock_data(hist_df, selected_symbol)
    
    # Date bounds
    min_date = stock_df["Date"].min().to_pydatetime()
    max_date = stock_df["Date"].max().to_pydatetime()
    
    # Default selection: show the last 5 years of history to prevent overwhelming the browser
    default_start = max(min_date, max_date - pd.Timedelta(days=5*365))
    
    start_date, end_date = st.sidebar.date_input(
        "Date Range Selection",
        value=(default_start, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Apply date filters
    selected_df = stock_df[(stock_df["Date"] >= pd.to_datetime(start_date)) & (stock_df["Date"] <= pd.to_datetime(end_date))].copy()
    
    if selected_df.empty:
        st.warning("No data found for the selected date range.")
        st.stop()
        
    # Calculate dynamic performance score
    r_min = selected_df["return_20d"].min()
    r_max = selected_df["return_20d"].max()
    if r_max != r_min:
        return_score = (selected_df["return_20d"] - r_min) / (r_max - r_min) * 100
    else:
        return_score = pd.Series(50.0, index=selected_df.index)
        
    risk_score_inv = 100 - selected_df["risk_score_dynamic"].clip(0, 100)
    momentum_score_norm = selected_df["momentum_score"].clip(0, 100)
    trend_score_norm = selected_df["trend_score"].clip(0, 100)
    
    selected_df["Historical_Performance_Score"] = (return_score + risk_score_inv + momentum_score_norm + trend_score_norm) / 4
    
    # Downsample for charts to weekly if the range contains too many daily observations to prevent browser memory/SVG engine crash
    if len(selected_df) > 300:
        plot_df = selected_df.set_index("Date").resample("W").first().reset_index()
    else:
        plot_df = selected_df.copy()
        
    # 1. Historical Overview KPI Metrics
    show_overview(selected_df)
    
    # 2. Charts Sections
    st.markdown("---")
    st.markdown('<div class="section-header">📈 Price & Return Intelligence</div>', unsafe_allow_html=True)
    col_price, col_ret = st.columns([1, 1])
    with col_price:
        show_price_intelligence(plot_df)
    with col_ret:
        show_return_intelligence(plot_df)
        
    st.markdown("---")
    st.markdown('<div class="section-header">🛡️ Risk & Regime Intelligence</div>', unsafe_allow_html=True)
    col_risk, col_reg = st.columns([1, 1])
    with col_risk:
        show_risk_intelligence(plot_df)
    with col_reg:
        show_regime_intelligence(plot_df)
        
    st.markdown("---")
    st.markdown('<div class="section-header">🔄 Trend & Momentum Intelligence</div>', unsafe_allow_html=True)
    show_trend_momentum_intelligence(plot_df)
    
    st.markdown("---")
    st.markdown('<div class="section-header">📊 Diagnostics & Technicals</div>', unsafe_allow_html=True)
    show_performance_diagnostics(plot_df)
    
    st.markdown("---")
    show_ai_report(selected_df, selected_symbol)

# ----------------------------------------------------
# 4d. Market Intelligence Workstation Functions
# ----------------------------------------------------

@st.cache_data
def load_market_data():
    """Loads and caches all necessary market intelligence datasets."""
    mi = pd.read_parquet("data/processed/market_intelligence.parquet")
    m_regime = pd.read_parquet("data/processed/market_regime_summary.parquet")
    m_regime["Date"] = pd.to_datetime(m_regime["Date"])
    m_breadth = pd.read_parquet("data/processed/market_breadth.parquet")
    m_breadth["Date"] = pd.to_datetime(m_breadth["Date"])
    sector_analysis = pd.read_csv("data/processed/sector_analysis.csv")
    master = pd.read_parquet("data/processed/investment_intelligence_master.parquet")
    master["Intelligence_Score_Pct"] = master["Intelligence_Score"] * 100
    return mi, m_regime, m_breadth, sector_analysis, master

def show_market_overview(mi, master):
    """Renders title, description, and high-level market metrics."""
    health = mi["market_health_score"].iloc[0]
    outlook = mi["market_outlook"].iloc[0]
    top_sec = mi["top_sector"].iloc[0]
    weak_sec = mi["weakest_sector"].iloc[0]
    imp_sec = mi["most_improving_sector"].iloc[0]
    weaken_sec = mi["most_weakening_sector"].iloc[0]
    
    # Calculate Market Strength Index
    avg_trend = master["trend_score"].mean()
    avg_momentum = master["momentum_score"].mean()
    avg_risk_inv = 100 - master["Risk_Score"].mean()
    market_strength = (avg_trend + avg_momentum + health + avg_risk_inv) / 4
    
    st.title("🌐 Market Intelligence Workstation")
    st.markdown("<p style='color: #CBD5E1; font-size: 1.15rem; margin-top: -10px;'>Analyze macro-market conditions, sector rotation, participation breadth, capital risk environments, and AI chief strategist allocation telemetry.</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Market Health Score", f"{health:.1f} / 100", help="Overall health score of the market based on internal models.")
    with col2:
        st.metric("Market Strength Index", f"{market_strength:.1f} / 100", help="Composite of average trend, momentum, health score, and risk.")
    with col3:
        # Extract only the first sentence of the outlook to keep the HUD card extremely clean,
        # but supply the full detailed outlook in the tooltip help.
        outlook_short = outlook.split(".")[0].strip() + "." if "." in outlook else outlook
        st.metric("Current Market Outlook", outlook_short, help=outlook)
        
    col4, col5, col6, col7 = st.columns(4)
    col4.metric("Leading Sector", format_sector_name(top_sec))
    col5.metric("Weakest Sector", format_sector_name(weak_sec))
    col6.metric("Improving Sector", format_sector_name(imp_sec))
    col7.metric("Weakening Sector", format_sector_name(weaken_sec))

def show_regime_analysis(m_regime):
    """Renders regime distribution and historical stacked area timeline."""
    latest = m_regime.iloc[-1]
    
    # Determine dominant regime
    regimes_dict = {"Bull": latest["bull_pct"], "Bear": latest["bear_pct"], "Sideways": latest["sideways_pct"]}
    current_regime = max(regimes_dict, key=regimes_dict.get)
    
    # Display dominant regime
    regime_colors = {"Bull": "#00E676", "Sideways": "#FFA000", "Bear": "#FF3D00"}
    st.markdown(f"### Current Dominant Regime: <span style='color: {regime_colors[current_regime]};'>{current_regime}</span>", unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Bull Regime Share", f"{latest['bull_pct']*100:.1f}%")
    c2.metric("Sideways Regime Share", f"{latest['sideways_pct']*100:.1f}%")
    c3.metric("Bear Regime Share", f"{latest['bear_pct']*100:.1f}%")
    
    # Downsample regime history for Plotly line/area charts
    if len(m_regime) > 300:
        plot_df = m_regime.set_index("Date").resample("W").first().reset_index()
    else:
        plot_df = m_regime.copy()
        
    plot_df["Bull (%)"] = plot_df["bull_pct"] * 100
    plot_df["Bear (%)"] = plot_df["bear_pct"] * 100
    plot_df["Sideways (%)"] = plot_df["sideways_pct"] * 100
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=plot_df["Date"], y=plot_df["Bull (%)"],
        mode='lines', line=dict(width=0.5, color='#00E676'),
        stackgroup='one', name='Bull (%)'
    ))
    fig.add_trace(go.Scatter(
        x=plot_df["Date"], y=plot_df["Sideways (%)"],
        mode='lines', line=dict(width=0.5, color='#FFA000'),
        stackgroup='one', name='Sideways (%)'
    ))
    fig.add_trace(go.Scatter(
        x=plot_df["Date"], y=plot_df["Bear (%)"],
        mode='lines', line=dict(width=0.5, color='#FF3D00'),
        stackgroup='one', name='Bear (%)'
    ))
    fig.update_layout(
        title="Historical Market Regime Composition Evolution",
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", range=[0, 100]),
        margin=dict(l=10, r=10, t=40, b=60),
        height=380,
        legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig, use_container_width=True)

def show_breadth_analysis(m_breadth, master):
    """Renders market breadth distributions and historical participation lines."""
    # Current breadth based on trend_score
    advancing_cnt = (master["trend_score"] > 50).sum()
    declining_cnt = (master["trend_score"] < 50).sum()
    neutral_cnt = (master["trend_score"] == 50).sum()
    
    st.markdown("### Current Market Breadth (Participation)")
    c1, c2, c3 = st.columns(3)
    c1.metric("Advancing (Trend > 50)", f"{advancing_cnt} Stocks")
    c2.metric("Declining (Trend < 50)", f"{declining_cnt} Stocks")
    c3.metric("Neutral (Trend = 50)", f"{neutral_cnt} Stocks")
    
    # Pie chart for current breadth
    breadth_pie = pd.DataFrame({
        "Status": ["Advancing", "Declining", "Neutral"],
        "Stocks Count": [advancing_cnt, declining_cnt, neutral_cnt]
    })
    fig_pie = px.pie(
        breadth_pie,
        values="Stocks Count",
        names="Status",
        title="Market Breadth Distribution (Current)",
        color="Status",
        color_discrete_map={"Advancing": "#00E676", "Declining": "#FF3D00", "Neutral": "#FFA000"}
    )
    fig_pie.update_layout(
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        margin=dict(l=10, r=10, t=40, b=10),
        height=320
    )
    fig_pie.update_traces(textinfo="percent+label", hovertemplate="<b>Status: %{label}</b><br>Count: %{value}<extra></extra>")
    st.plotly_chart(fig_pie, use_container_width=True)
    
    # Historical Breadth line chart
    if len(m_breadth) > 300:
        plot_df = m_breadth.set_index("Date").resample("W").first().reset_index()
    else:
        plot_df = m_breadth.copy()
        
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(x=plot_df["Date"], y=plot_df["advancing_stocks"], mode="lines", name="Advancing", line=dict(color="#00E676", width=1.5)))
    fig_line.add_trace(go.Scatter(x=plot_df["Date"], y=plot_df["declining_stocks"], mode="lines", name="Declining", line=dict(color="#FF3D00", width=1.5)))
    fig_line.update_layout(
        title="Historical Market Breadth Timeline",
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
        margin=dict(l=10, r=10, t=40, b=60),
        height=350,
        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig_line, use_container_width=True)

def show_sector_analysis(sector_analysis, master):
    """Calculates sector rankings, rotation, and outputs leaders/laggards dashboards."""
    rankings = []
    sectors = master["Sector"].unique()
    for sec in sectors:
        sec_df = master[master["Sector"] == sec]
        avg_t = sec_df["trend_score"].mean()
        avg_m = sec_df["momentum_score"].mean()
        avg_r = sec_df["Annual_Return"].mean() * 100
        avg_i = sec_df["Intelligence_Score"].mean() * 100
        avg_risk = sec_df["Risk_Score"].mean()
        avg_evo = sec_df["evolution_score"].mean()
        
        # Calculate Sector Leadership Score (0-100)
        lead_score = np.clip((avg_t + avg_m + avg_r + avg_i) / 4, 0, 100)
        
        rankings.append({
            "Sector": sec,
            "Formatted Sector": format_sector_name(sec),
            "Avg Trend Score": avg_t,
            "Avg Momentum": avg_m,
            "Avg Return (%)": avg_r,
            "Avg Intelligence Score (%)": avg_i,
            "Sector Leadership Score": lead_score,
            "Sector Risk Score": avg_risk,
            "Avg Evolution Score": avg_evo
        })
    rankings_df = pd.DataFrame(rankings).sort_values(by="Sector Leadership Score", ascending=False).reset_index(drop=True)
    
    # Store rankings_df in session state for export
    st.session_state["sector_rankings_df"] = rankings_df
    
    col_t1, col_t2 = st.columns([7, 3])
    
    with col_t1:
        st.markdown("### Sector Leadership Leaderboard")
        col_config = {
            "Formatted Sector": st.column_config.TextColumn("Sector"),
            "Sector Leadership Score": st.column_config.ProgressColumn(
                "Leadership Score",
                help="Composite Sector Strength Score (0-100)",
                format="%.1f",
                min_value=0.0,
                max_value=100.0
            ),
            "Avg Trend Score": st.column_config.NumberColumn("Avg Trend", format="%.1f"),
            "Avg Momentum": st.column_config.NumberColumn("Avg Momentum", format="%.1f"),
            "Avg Return (%)": st.column_config.NumberColumn("Avg Return", format="+%.2f%%"),
            "Sector Risk Score": st.column_config.NumberColumn("Risk Score", format="%.1f")
        }
        st.dataframe(
            rankings_df[["Formatted Sector", "Sector Leadership Score", "Avg Trend Score", "Avg Momentum", "Avg Return (%)", "Sector Risk Score"]],
            column_config=col_config,
            hide_index=True,
            use_container_width=True
        )
        
    with col_t2:
        st.markdown("### Leadership Rankings")
        top_3 = rankings_df.head(3)
        bot_3 = rankings_df.tail(3).iloc[::-1]
        
        st.markdown("**Top Performing Sectors:**")
        for idx, row in top_3.iterrows():
            st.markdown(f"🏆 **{row['Formatted Sector']}** (Score: `{row['Sector Leadership Score']:.1f}`)")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Bottom Performing Sectors:**")
        for idx, row in bot_3.iterrows():
            st.markdown(f"⚠️ **{row['Formatted Sector']}** (Score: `{row['Sector Leadership Score']:.1f}`)")
            
    # Chart 1: Sector Leadership Bar Chart
    st.markdown("---")
    fig_bar = px.bar(
        rankings_df,
        x="Sector Leadership Score",
        y="Formatted Sector",
        orientation="h",
        title="Sector Strength Rankings (Leadership Score)",
        color="Sector Leadership Score",
        color_continuous_scale=["#005F73", "#00E676"]
    )
    fig_bar.update_layout(
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        coloraxis_showscale=False,
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(showgrid=False, title=None),
        margin=dict(l=10, r=10, t=40, b=10),
        height=380
    )
    st.plotly_chart(fig_bar, use_container_width=True)
    
    # Chart 2: Sector Rotation Scatter Plot
    # X = Average Momentum, Y = Average Evolution Score (improving/weakening)
    fig_scatter = px.scatter(
        rankings_df,
        x="Avg Momentum",
        y="Avg Evolution Score",
        size="Sector Leadership Score",
        color="Formatted Sector",
        hover_name="Formatted Sector",
        title="Sector Rotation Mapping (X=Momentum, Y=Acceleration Score)",
        labels={"Avg Momentum": "Average Momentum Score", "Avg Evolution Score": "Average Evolution Score (Trend Change)"},
        size_max=30
    )
    # Add quadrant reference lines
    fig_scatter.add_vline(x=rankings_df["Avg Momentum"].mean(), line_dash="dash", line_color="rgba(255,255,255,0.25)")
    fig_scatter.add_hline(y=0, line_dash="dash", line_color="rgba(255,255,255,0.25)")
    
    fig_scatter.update_layout(
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
        margin=dict(l=10, r=10, t=40, b=10),
        height=400
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

def show_market_momentum_analysis(master):
    """Renders score averages and distribution histograms for Trend, Momentum, and Risk."""
    m_mom = master["momentum_score"].mean()
    m_trend = master["trend_score"].mean()
    m_vol = master["Volatility"].mean() * 100
    m_risk = master["Risk_Score"].mean()
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg Momentum Score", f"{m_mom:.1f} / 100")
    c2.metric("Avg Trend Score", f"{m_trend:.1f} / 100")
    c3.metric("Avg Stock Volatility", f"{m_vol:.2f}%")
    c4.metric("Avg Market Risk Score", f"{m_risk:.1f} / 100")
    
    col_h1, col_h2, col_h3 = st.columns(3)
    
    with col_h1:
        fig1 = px.histogram(master, x="trend_score", nbins=10, title="Trend Score Distribution (All Stocks)", color_discrete_sequence=["#00E676"])
        fig1.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False, title="Trend Score"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=300,
            bargap=0.08
        )
        st.plotly_chart(fig1, use_container_width=True)
        
    with col_h2:
        fig2 = px.histogram(master, x="momentum_score", nbins=10, title="Momentum Score Distribution (All Stocks)", color_discrete_sequence=["#00B0FF"])
        fig2.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False, title="Momentum Score"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=300,
            bargap=0.08
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    with col_h3:
        fig3 = px.histogram(master, x="Risk_Score", nbins=10, title="Risk Score Distribution (All Stocks)", color_discrete_sequence=["#FFA000"])
        fig3.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False, title="Risk Score"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=10),
            height=300,
            bargap=0.08
        )
        st.plotly_chart(fig3, use_container_width=True)

def show_sector_opportunity_intelligence(master):
    """Renders Finviz-style sector treemap opportunity heatmaps and leaderboard table."""
    st.markdown("### Finviz-style Market Sector Heatmap")
    
    df_plot = master.copy()
    df_plot["Sector"] = df_plot["Sector"].apply(format_sector_name)
    df_plot["Intelligence Score (%)"] = df_plot["Intelligence_Score_Pct"]
    df_plot["Annual Return (%)"] = df_plot["Annual_Return"] * 100
    
    # Recommendation color mapping
    color_map = {
        "Strong Buy": "#00E676",
        "Buy": "#00B0FF",
        "Hold": "#FFA000",
        "Reduce": "#E91E63",
        "Sell": "#F44336"
    }
    
    fig = px.treemap(
        df_plot,
        path=["Sector", "Symbol"],
        values="Intelligence Score (%)",
        color="Recommendation_Final",
        color_discrete_map=color_map,
        title="Sector Heatmap (Size = Intelligence Score, Color = Recommendation)"
    )
    fig.update_layout(
        template="plotly_dark",
        font_family="Outfit",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        margin=dict(l=0, r=0, t=40, b=0),
        height=420
    )
    fig.update_traces(
        textinfo="label+value",
        textfont=dict(size=13, color="#FFFFFF", family="Outfit"),
        marker=dict(line=dict(width=1.5, color="rgba(255, 255, 255, 0.15)")),
        hovertemplate="<b>Sector/Symbol: %{label}</b><br>Score: %{value:.1f}%<extra></extra>"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Top Stock Opportunities per Sector
    st.markdown("### Top Alpha Stock Opportunities by Sector")
    opps = []
    sectors = master["Sector"].unique()
    for sec in sectors:
        sec_df = master[master["Sector"] == sec]
        best_stock = sec_df.sort_values(by="Intelligence_Score", ascending=False).iloc[0]
        opps.append({
            "Sector": format_sector_name(sec),
            "Best Stock": best_stock["Symbol"],
            "Recommendation": best_stock["Recommendation_Final"],
            "Expected Return (%)": best_stock["Annual_Return"] * 100,
            "Intelligence Score (%)": best_stock["Intelligence_Score_Pct"]
        })
    opps_df = pd.DataFrame(opps).sort_values(by="Intelligence Score (%)", ascending=False).reset_index(drop=True)
    
    st.dataframe(
        opps_df,
        column_config={
            "Sector": st.column_config.TextColumn("Sector"),
            "Best Stock": st.column_config.TextColumn("Best Stock Opportunity"),
            "Recommendation": st.column_config.TextColumn("AI Rating"),
            "Expected Return (%)": st.column_config.NumberColumn("Expected Return", format="+%.1f%%"),
            "Intelligence Score (%)": st.column_config.ProgressColumn(
                "Intelligence Score",
                format="%.1f%%",
                min_value=0.0,
                max_value=100.0
            )
        },
        hide_index=True,
        use_container_width=True
    )

def show_market_report(mi, m_breadth, sector_analysis, master):
    """Generates the Institutional AI Chief Market Strategist report and export controls."""
    health = mi["market_health_score"].iloc[0]
    outlook = mi["market_outlook"].iloc[0]
    top_sec = mi["top_sector"].iloc[0]
    weak_sec = mi["weakest_sector"].iloc[0]
    imp_sec = mi["most_improving_sector"].iloc[0]
    weaken_sec = mi["most_weakening_sector"].iloc[0]
    
    # Breadth stats
    advancing_cnt = (master["trend_score"] > 50).sum()
    declining_cnt = (master["trend_score"] < 50).sum()
    
    # Build text content dynamically
    summary_text = f"The market remains moderately healthy with a health score of {health:.1f}/100. {format_sector_name(top_sec)} continues to lead while {format_sector_name(weak_sec)} remains the weakest sector. Market breadth remains positive with more advancing stocks ({advancing_cnt}) than declining stocks ({declining_cnt}). Overall market conditions remain {outlook.lower()}."
    strategy_text = f"Investors may consider focusing on improving sectors such as {format_sector_name(imp_sec)} and IT, while remaining cautious toward weakening sectors like {format_sector_name(weaken_sec)} and METALS."
    risk_text = f"Market risk remains moderate (Average Risk: {master['Risk_Score'].mean():.1f}/100) and does not currently indicate stress conditions. Focus on capital preservation in sectors with high volatility spikes."
    
    # Render PDF Strategist Card
    st.markdown(f"""<div class="outlook-card" style="border-left: 5px solid #00B0FF;">
<h3 style="color: #00B0FF; margin-top: 0; font-size: 1.35rem;">🧠 Institutional AI Chief Market Strategist</h3>

<div style="margin: 15px 0;">
<p style="font-size: 1.05rem; line-height: 1.6; color: #F1F5F9; margin-bottom: 15px; text-align: justify;">
<strong>📊 Market Summary:</strong> {summary_text}
</p>
<p style="font-size: 1.05rem; line-height: 1.6; color: #F1F5F9; margin-bottom: 15px; text-align: justify;">
<strong>🎯 Allocation Strategy:</strong> {strategy_text}
</p>
<p style="font-size: 1.05rem; line-height: 1.6; color: #F1F5F9; margin-bottom: 0; text-align: justify;">
<strong>🚨 Risk commentary:</strong> {risk_text}
</p>
</div>
</div>""", unsafe_allow_html=True)
    
    # Export Features
    st.markdown("### 📥 Macro Exporter Console")
    col_ex1, col_ex2, col_ex3 = st.columns(3)
    
    with col_ex1:
        # Sector Rankings
        if "sector_rankings_df" in st.session_state:
            sector_csv = st.session_state["sector_rankings_df"].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Sector Rankings (CSV)",
                data=sector_csv,
                file_name="investiq_sector_rankings.csv",
                mime="text/csv",
                key="download-sector-rankings"
            )
            
    with col_ex2:
        # Breadth Timeline
        breadth_csv = m_breadth.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Breadth Timeline (CSV)",
            data=breadth_csv,
            file_name="investiq_market_breadth.csv",
            mime="text/csv",
            key="download-market-breadth"
        )
        
    with col_ex3:
        # AI Report Text
        full_report_txt = f"""INVESTIQ AI CHIEF STRATEGIST REPORT
Date: 2021-03-30
Market Health Score: {health:.1f}/100
Market Outlook: {outlook}

MARKET SUMMARY:
{summary_text}

ALLOCATION STRATEGY:
{strategy_text}

RISK COMMENTARY:
{risk_text}
"""
        st.download_button(
            label="Download Strategist Report (TXT)",
            data=full_report_txt.encode('utf-8'),
            file_name="investiq_strategist_report.txt",
            mime="text/plain",
            key="download-strategist-report"
        )

def show_market_intelligence():
    """Main rendering entrypoint for the Market Intelligence Workstation page."""
    apply_custom_style()
    
    # Ingest data
    try:
        mi, m_regime, m_breadth, sector_analysis, master = load_market_data()
    except Exception as e:
        st.error(f"Error loading market intelligence data: {e}")
        st.info("Ensure all files are located in data/processed/")
        st.stop()
        
    # 1. Market Overview & Header
    show_market_overview(mi, master)
    
    # Tabs layout for different macro analytics sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🌐 Regime & Breadth",
        "📊 Sector Leadership & Rotation",
        "⚡ Market Momentum & telemetries",
        "🎯 Sector Opportunity Heatmaps",
        "🧠 AI Market Strategist & Report"
    ])
    
    with tab1:
        st.markdown('<div class="section-header">📅 Market Regime & Breadth Analysis</div>', unsafe_allow_html=True)
        col_reg, col_breadth = st.columns([1, 1])
        with col_reg:
            show_regime_analysis(m_regime)
        with col_breadth:
            show_breadth_analysis(m_breadth, master)
            
    with tab2:
        st.markdown('<div class="section-header">📊 Sector Leadership & Rotation Telemetry</div>', unsafe_allow_html=True)
        show_sector_analysis(sector_analysis, master)
        
    with tab3:
        st.markdown('<div class="section-header">⚡ Market Momentum & Score Distributions</div>', unsafe_allow_html=True)
        show_market_momentum_analysis(master)
        
    with tab4:
        st.markdown('<div class="section-header">🎯 Sector Opportunity Intelligence & Heatmaps</div>', unsafe_allow_html=True)
        show_sector_opportunity_intelligence(master)
        
    with tab5:
        st.markdown('<div class="section-header">🧠 Institutional AI Market Strategist Report</div>', unsafe_allow_html=True)
        show_market_report(mi, m_breadth, sector_analysis, master)

# ----------------------------------------------------
# 4e. Portfolio Intelligence Workstation Functions
# ----------------------------------------------------

@st.cache_data
def load_portfolio_data():
    """Loads and caches all necessary portfolio intelligence datasets."""
    p_summary = pd.read_csv("data/processed/portfolio_summary.csv")
    p_risk = pd.read_csv("data/processed/portfolio_risk_metrics.csv")
    p_cons = pd.read_csv("data/processed/portfolio_conservative.csv")
    p_bal = pd.read_csv("data/processed/portfolio_balanced.csv")
    p_aggr = pd.read_csv("data/processed/portfolio_aggressive.csv")
    
    # Preprocess and clean holdings datasets
    for df in [p_cons, p_bal, p_aggr]:
        if "Weight" not in df.columns and "weight" in df.columns:
            df["Weight"] = df["weight"]
        if "Recommendation" in df.columns:
            df["Recommendation"] = df["Recommendation"].replace("Avoid", "Sell")
            
    # Load investment intelligence master to join sectors
    master = pd.read_parquet("data/processed/investment_intelligence_master.parquet")
    
    # Map Symbol to Sector and Company Name
    symbol_to_sector = master.set_index("Symbol")["Sector"].to_dict()
    
    # Map Symbol to Company Name using stock_metadata.csv
    try:
        metadata = pd.read_csv("data/raw/stock_metadata.csv")
        symbol_to_name = metadata.set_index("Symbol")["Company Name"].to_dict()
    except Exception:
        symbol_to_name = {}
    
    for df in [p_cons, p_bal, p_aggr]:
        df["Sector"] = df["Symbol"].map(symbol_to_sector).fillna("Other")
        df["Company_Name"] = df["Symbol"].map(symbol_to_name).fillna("N/A")
        
    return p_summary, p_risk, p_cons, p_bal, p_aggr

def calculate_portfolio_indices(holdings_df, summary_row, risk_row):
    """Calculates advanced portfolio quality, diversification, and risk efficiency indices (0-100)."""
    # 1. Diversification Score (0-100)
    weights = holdings_df["Weight"].values
    hhi_holdings = np.sum(weights ** 2)
    
    # Sector concentration HHI
    sector_weights = holdings_df.groupby("Sector")["Weight"].sum().values
    hhi_sectors = np.sum(sector_weights ** 2)
    
    # Diversification = 50 * (1 - HHI_holdings) + 50 * (1 - HHI_sectors)
    div_score = (50 * (1 - hhi_holdings) + 50 * (1 - hhi_sectors)) * 100 / (50 + 50)
    
    # 2. Risk Efficiency Score (0-100)
    # Based on Sharpe and Sortino ratios
    sharpe = float(summary_row["Sharpe"])
    sortino = float(summary_row.get("Sortino", 2.0))
    risk_eff = np.clip(((sharpe * 0.6 + sortino * 0.4) / 3.0) * 100, 0, 100)
    
    # 3. Portfolio Quality Score (0-100)
    # Combine: Return, Sharpe, Drawdown, Risk
    ret_val = float(summary_row["Expected_Return"])
    vol_val = float(summary_row["Volatility"])
    dd_val = abs(float(summary_row["Max_Drawdown"]))
    
    ret_score = np.clip(ret_val * 200, 0, 100)
    sharpe_score = np.clip(sharpe * 50, 0, 100)
    vol_score = np.clip((1 - vol_val) * 100, 0, 100)
    dd_score = np.clip((1 - dd_val) * 100, 0, 100)
    
    quality_score = (ret_score * 0.3 + sharpe_score * 0.3 + vol_score * 0.2 + dd_score * 0.2)
    
    return float(quality_score), float(div_score), float(risk_eff)

def show_portfolio_intelligence():
    """Main rendering entrypoint for the Portfolio Intelligence Workstation page."""
    apply_custom_style()
    
    st.title("💼 Portfolio Intelligence Workstation")
    st.markdown("<p style='color: #CBD5E1; font-size: 1.15rem; margin-top: -10px;'>Compare investment portfolios, understand risk-return tradeoffs, and identify the best portfolio for your investment style.</p>", unsafe_allow_html=True)
    
    # Ingest data
    try:
        p_summary, p_risk, p_cons, p_bal, p_aggr = load_portfolio_data()
    except Exception as e:
        st.error(f"Error loading portfolio data: {e}")
        st.info("Ensure portfolio datasets exist under data/processed/")
        st.stop()
        
    # Section 2: Side-by-side KPI cards comparing the portfolios
    st.markdown('<div class="section-header">📊 Portfolio Risk-Return Comparison</div>', unsafe_allow_html=True)
    
    col_port1, col_port2, col_port3 = st.columns(3)
    
    portfolios_data = {
        "Conservative": (p_summary[p_summary["Portfolio"] == "Conservative"].iloc[0], "🛡️ Preservation Focus"),
        "Balanced": (p_summary[p_summary["Portfolio"] == "Balanced"].iloc[0], "⚖️ Balanced Growth"),
        "Aggressive": (p_summary[p_summary["Portfolio"] == "Aggressive"].iloc[0], "🔥 Aggressive Alpha")
    }
    
    for (port_name, (row, subtitle)), col in zip(portfolios_data.items(), [col_port1, col_port2, col_port3]):
        with col:
            st.markdown(f"""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2); text-align: center; margin-bottom: 20px;">
                    <h3 style="margin: 0; color: #FFFFFF; font-size: 1.35rem;">{port_name}</h3>
                    <p style="margin: 5px 0 15px 0; color: #CBD5E1; font-size: 0.85rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em;">{subtitle}</p>
                </div>
            """, unsafe_allow_html=True)
            
            sub_col1, sub_col2 = st.columns(2)
            with sub_col1:
                st.metric("Expected Return", f"{row['Expected_Return']:.1%}")
                st.metric("Sharpe Ratio", f"{row['Sharpe']:.2f}")
            with sub_col2:
                st.metric("Volatility", f"{row['Volatility']:.1%}")
                st.metric("Max Drawdown", f"{row['Max_Drawdown']:.1%}")
                
    # Tab navigation
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🔍 Portfolio Deep Dive",
        "🛡️ Risk Intelligence",
        "⚡ Stress Testing",
        "💡 Optimization & Rankings",
        "🧠 AI Portfolio Strategist"
    ])
    
    # Map portfolio names to dataframes
    holdings_map = {
        "Conservative": p_cons,
        "Balanced": p_bal,
        "Aggressive": p_aggr
    }
    
    with tab1:
        st.markdown('<div class="section-header">🔍 Portfolio Composition & Details</div>', unsafe_allow_html=True)
        
        selected_port = st.selectbox("Select Portfolio to Deep Dive", ["Conservative", "Balanced", "Aggressive"], key="deep-dive-selectbox")
        holdings_df = holdings_map[selected_port]
        
        summary_row = p_summary[p_summary["Portfolio"] == selected_port].iloc[0]
        risk_row = p_risk[p_risk["Portfolio"] == selected_port].iloc[0]
        
        # Calculate Advanced Scores
        quality_score, div_score, risk_eff_score = calculate_portfolio_indices(holdings_df, summary_row, risk_row)
        
        # Display Advanced Scores
        st.markdown(f"""
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 15px; margin-bottom: 25px; text-align: center;">
                <div class="hud-card">
                    <div class="hud-title">Portfolio Quality Score</div>
                    <div class="hud-value" style="color: #00E676;">{quality_score:.1f}<span style='font-size:0.95rem; color:#CBD5E1;'> /100</span></div>
                </div>
                <div class="hud-card">
                    <div class="hud-title">Diversification Score</div>
                    <div class="hud-value" style="color: #00B0FF;">{div_score:.1f}<span style='font-size:0.95rem; color:#CBD5E1;'> /100</span></div>
                </div>
                <div class="hud-card">
                    <div class="hud-title">Risk Efficiency Score</div>
                    <div class="hud-value" style="color: #FFA000;">{risk_eff_score:.1f}<span style='font-size:0.95rem; color:#CBD5E1;'> /100</span></div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Composition Analysis Grid
        c_detail1, c_detail2 = st.columns([6, 4])
        with c_detail1:
            st.markdown("### Portfolio Holdings")
            # Format holdings table for display
            disp_df = holdings_df[["Symbol", "Company_Name", "Weight", "Annual_Return", "Annual_Volatility", "Sharpe_Ratio", "Recommendation"]].copy()
            disp_df["Weight"] = disp_df["Weight"].map(lambda x: f"{x:.1%}")
            disp_df["Annual_Return"] = disp_df["Annual_Return"].map(lambda x: f"{x:.1%}")
            disp_df["Annual_Volatility"] = disp_df["Annual_Volatility"].map(lambda x: f"{x:.1%}")
            disp_df["Sharpe_Ratio"] = disp_df["Sharpe_Ratio"].map(lambda x: f"{x:.2f}")
            
            st.dataframe(
                disp_df,
                column_config={
                    "Symbol": st.column_config.TextColumn("Symbol"),
                    "Company_Name": st.column_config.TextColumn("Company"),
                    "Weight": st.column_config.TextColumn("Allocation Weight"),
                    "Annual_Return": st.column_config.TextColumn("Annual Return"),
                    "Annual_Volatility": st.column_config.TextColumn("Volatility"),
                    "Sharpe_Ratio": st.column_config.TextColumn("Sharpe Ratio"),
                    "Recommendation": st.column_config.TextColumn("Signal")
                },
                hide_index=True,
                use_container_width=True
            )
            
        with c_detail2:
            st.markdown("### Portfolio Characteristics")
            char_data = {
                "Historical Return (1Y)": f"{risk_row['Annual_Return']:.1%}",
                "Expected Annual Return": f"{summary_row['Expected_Return']:.1%}",
                "Portfolio Volatility": f"{risk_row['Volatility']:.1%}",
                "Sharpe Ratio": f"{risk_row['Sharpe']:.2f}",
                "Sortino Ratio": f"{risk_row['Sortino']:.2f}",
                "Max Drawdown": f"{risk_row['Max_Drawdown']:.1%}",
                "VaR (95% Daily)": f"{risk_row['VaR_95']:.2%}",
                "CVaR (95% Daily)": f"{risk_row['CVaR_95']:.2%}",
                "Portfolio Beta": f"{risk_row['Beta']:.2f}",
                "Portfolio Alpha (vs Benchmark)": f"{risk_row['Alpha']:.1%}",
                "Tracking Error": f"{risk_row['Tracking_Error']:.1%}",
                "Information Ratio": f"{risk_row['Information_Ratio']:.2f}"
            }
            
            char_df = pd.DataFrame(char_data.items(), columns=["Metric", "Value"])
            st.dataframe(char_df, hide_index=True, use_container_width=True)
            
        # Allocation Analysis Charts Row
        st.markdown('<div class="section-header">📊 Allocation Analysis</div>', unsafe_allow_html=True)
        col_c1, col_c2, col_c3 = st.columns(3)
        
        with col_c1:
            fig_pie = px.pie(
                holdings_df,
                values="Weight",
                names="Symbol",
                title="Holdings Allocation",
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig_pie.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                margin=dict(l=10, r=10, t=50, b=10),
                height=320,
                showlegend=False
            )
            fig_pie.update_traces(textinfo="label+percent", hovertemplate="<b>Asset: %{label}</b><br>Allocation: %{percent}<extra></extra>")
            st.plotly_chart(fig_pie, use_container_width=True)
            
        with col_c2:
            sector_alloc = holdings_df.groupby("Sector")["Weight"].sum().reset_index().sort_values(by="Weight", ascending=False)
            fig_sec = px.bar(
                sector_alloc,
                x="Sector",
                y="Weight",
                title="Sector Allocation",
                color="Weight",
                color_continuous_scale=["#005F73", "#00E676"]
            )
            fig_sec.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickformat=".1%"),
                margin=dict(l=10, r=10, t=50, b=10),
                height=320,
                coloraxis_showscale=False
            )
            fig_sec.update_traces(hovertemplate="<b>Sector: %{x}</b><br>Allocation: %{y:.1%}<extra></extra>")
            st.plotly_chart(fig_sec, use_container_width=True)
            
        with col_c3:
            top_hold = holdings_df.sort_values(by="Weight", ascending=True)
            fig_hold = px.bar(
                top_hold,
                y="Symbol",
                x="Weight",
                orientation="h",
                title="Holdings Weight Concentration",
                color="Weight",
                color_continuous_scale=["#0A192F", "#00B0FF"]
            )
            fig_hold.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickformat=".1%"),
                yaxis=dict(showgrid=False, title=None),
                margin=dict(l=10, r=10, t=50, b=10),
                height=320,
                coloraxis_showscale=False
            )
            fig_hold.update_traces(hovertemplate="<b>Asset: %{y}</b><br>Allocation: %{x:.1%}<extra></extra>")
            st.plotly_chart(fig_hold, use_container_width=True)
            
    with tab2:
        st.markdown('<div class="section-header">🛡️ Portfolio Risk Intelligence & Profiles</div>', unsafe_allow_html=True)
        
        # Risk Comparison Table
        risk_comp_df = p_risk.copy()
        for col in ["Annual_Return", "Volatility", "Max_Drawdown", "VaR_95", "CVaR_95", "Alpha", "CAPM_Return", "Tracking_Error"]:
            risk_comp_df[col] = risk_comp_df[col].map(lambda x: f"{x:.1%}")
        for col in ["Sharpe", "Sortino", "Beta", "Information_Ratio"]:
            risk_comp_df[col] = risk_comp_df[col].map(lambda x: f"{x:.2f}")
            
        st.dataframe(risk_comp_df, hide_index=True, use_container_width=True)
        
        col_risk1, col_risk2 = st.columns(2)
        
        with col_risk1:
            melted_risk = pd.melt(
                p_risk[["Portfolio", "Volatility", "Sharpe", "Beta", "Max_Drawdown"]],
                id_vars=["Portfolio"],
                var_name="Risk Metric",
                value_name="Value"
            )
            melted_risk.loc[melted_risk["Risk Metric"] == "Max_Drawdown", "Value"] = melted_risk.loc[melted_risk["Risk Metric"] == "Max_Drawdown", "Value"].abs()
            melted_risk["Risk Metric"] = melted_risk["Risk Metric"].replace("Max_Drawdown", "Max Drawdown (Abs)")
            
            fig_risk_bar = px.bar(
                melted_risk,
                x="Risk Metric",
                y="Value",
                color="Portfolio",
                barmode="group",
                title="Risk Characteristics Comparison",
                color_discrete_map={"Conservative": "#00B0FF", "Balanced": "#FFA000", "Aggressive": "#FF3D00"}
            )
            fig_risk_bar.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
                margin=dict(l=10, r=10, t=40, b=60),
                height=350,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig_risk_bar, use_container_width=True)
            
        with col_risk2:
            fig_scatter = px.scatter(
                p_risk,
                x="Volatility",
                y="Annual_Return",
                size="Sharpe",
                color="Portfolio",
                text="Portfolio",
                title="Risk-Return Efficiency Plot",
                labels={"Volatility": "Annual Volatility (Risk)", "Annual_Return": "Annual Return (Performance)"},
                color_discrete_map={"Conservative": "#00B0FF", "Balanced": "#FFA000", "Aggressive": "#FF3D00"}
            )
            fig_scatter.update_traces(textposition="top center", marker=dict(sizeref=0.08, sizemode="area"))
            fig_scatter.update_layout(
                template="plotly_dark",
                font_family="Outfit",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#E2E8F0",
                xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickformat=".1%"),
                yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", tickformat=".1%"),
                margin=dict(l=10, r=10, t=40, b=60),
                height=350,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig_scatter, use_container_width=True)
            
    with tab3:
        st.markdown('<div class="section-header">⚡ Portfolio Stress Testing & Capital Shocks</div>', unsafe_allow_html=True)
        
        # User input for Stress Capital
        stress_capital = st.number_input("Enter Capital Allocation to Stress Test (₹)", min_value=10000, max_value=100000000, value=1000000, step=50000)
        
        st.markdown("### Crash Simulation Scenario Results")
        scenarios = {
            "Market Correction (-10%)": -0.10,
            "Severe Bear Market (-20%)": -0.20,
            "Systemic Financial Crisis (-30%)": -0.30
        }
        
        stress_results = []
        for port_name in ["Conservative", "Balanced", "Aggressive"]:
            risk_row = p_risk[p_risk["Portfolio"] == port_name].iloc[0]
            summary_row = p_summary[p_summary["Portfolio"] == port_name].iloc[0]
            beta = float(risk_row["Beta"])
            exp_ret = float(summary_row["Expected_Return"])
            
            for scen_name, crash_pct in scenarios.items():
                expected_loss_pct = crash_pct * beta
                expected_loss_val = stress_capital * expected_loss_pct
                remaining_capital = stress_capital + expected_loss_val
                
                # Recovery years = -loss_pct / exp_ret
                recovery_months = (-expected_loss_pct / exp_ret) * 12
                
                stress_results.append({
                    "Portfolio": port_name,
                    "Scenario": scen_name,
                    "Beta": beta,
                    "Expected Portfolio Loss": f"₹{abs(expected_loss_val):,.0f} ({abs(expected_loss_pct):.1%})",
                    "Remaining Capital": f"₹{remaining_capital:,.0f}",
                    "Recovery Estimate": f"{recovery_months:.1f} Months",
                    "rem_cap_num": remaining_capital
                })
                
        stress_df = pd.DataFrame(stress_results)
        st.dataframe(stress_df.drop(columns=["rem_cap_num"]), hide_index=True, use_container_width=True)
        
        # Stress Impact Visualisation
        st.markdown("### Stress Capital Impact Comparison")
        bar_data = []
        for r in stress_results:
            bar_data.append({
                "Portfolio": r["Portfolio"],
                "Capital State": r["Scenario"],
                "Capital (₹)": r["rem_cap_num"]
            })
        for port_name in ["Conservative", "Balanced", "Aggressive"]:
            bar_data.append({
                "Portfolio": port_name,
                "Capital State": "Original Capital",
                "Capital (₹)": stress_capital
            })
            
        bar_df = pd.DataFrame(bar_data)
        
        fig_stress = px.bar(
            bar_df,
            x="Portfolio",
            y="Capital (₹)",
            color="Capital State",
            barmode="group",
            title="Capital Capital Preservation Comparison",
            color_discrete_sequence=["#00E676", "#FFA000", "#FF9100", "#FF3D00"]
        )
        fig_stress.update_layout(
            template="plotly_dark",
            font_family="Outfit",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)"),
            margin=dict(l=10, r=10, t=40, b=60),
            height=380,
            legend=dict(orientation="h", yanchor="top", y=-0.15, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_stress, use_container_width=True)
        
    with tab4:
        st.markdown('<div class="section-header">💡 Optimization Insights & Rankings</div>', unsafe_allow_html=True)
        
        col_opt1, col_opt2 = st.columns([1, 1])
        
        with col_opt1:
            st.markdown("### Strategic Allocation Focus")
            st.info(
                "**Preservation Focus (Conservative):** Designed for capital protection and low drawdowns. "
                "Asset selection emphasizes high-conviction Blue Chips with steady cash flow, high Sharpe ratios, and low volatility.\n\n"
                "**Balanced Growth Focus (Balanced):** Balanced capital appreciation and preservation. "
                "Allocation combines stable defensive sectors with selected high-growth stocks, optimizing overall Sharpe efficiency.\n\n"
                "**Aggressive Growth Focus (Aggressive):** Maximum potential return focus. "
                "Assets selected are dominated by highly volatile, cyclical sector leaders with high expected alpha and momentum."
            )
            
        with col_opt2:
            st.markdown("### Portfolio Leaderboard Rankings")
            
            rank_data = []
            for port_name in ["Conservative", "Balanced", "Aggressive"]:
                summary_row = p_summary[p_summary["Portfolio"] == port_name].iloc[0]
                risk_row = p_risk[p_risk["Portfolio"] == port_name].iloc[0]
                
                quality_score, div_score, risk_eff = calculate_portfolio_indices(holdings_map[port_name], summary_row, risk_row)
                
                rank_data.append({
                    "Portfolio": port_name,
                    "Expected Return": summary_row["Expected_Return"],
                    "Risk (Volatility)": risk_row["Volatility"],
                    "Sharpe Ratio": risk_row["Sharpe"],
                    "Quality Score": quality_score,
                    "Diversification": div_score,
                    "Risk Efficiency": risk_eff
                })
                
            rank_df = pd.DataFrame(rank_data)
            
            rank_df["Return Rank"] = rank_df["Expected Return"].rank(ascending=False).map(lambda x: f"#{x:.0f}")
            rank_df["Sharpe Rank"] = rank_df["Sharpe Ratio"].rank(ascending=False).map(lambda x: f"#{x:.0f}")
            rank_df["Risk Rank"] = rank_df["Risk (Volatility)"].rank(ascending=True).map(lambda x: f"#{x:.0f} (Lowest)")
            rank_df["Quality Rank"] = rank_df["Quality Score"].rank(ascending=False).map(lambda x: f"#{x:.0f}")
            
            disp_rank = rank_df[["Portfolio", "Return Rank", "Sharpe Rank", "Risk Rank", "Quality Rank"]].copy()
            st.dataframe(disp_rank, hide_index=True, use_container_width=True)
            
        # Top holdings contributors
        st.markdown("### Asset Contribution Diagnostics")
        sel_diag_port = st.selectbox("Select Portfolio for Contribution Analysis", ["Conservative", "Balanced", "Aggressive"], key="diag-selectbox")
        diag_holdings = holdings_map[sel_diag_port]
        
        col_diag1, col_diag2, col_diag3 = st.columns(3)
        
        with col_diag1:
            st.markdown("**Top Performance Contributors**")
            top_perf = diag_holdings.sort_values(by="Annual_Return", ascending=False).head(3)
            st.dataframe(top_perf[["Symbol", "Annual_Return", "Weight"]], hide_index=True, use_container_width=True)
            
        with col_diag2:
            st.markdown("**Best Conviction Holdings**")
            conv_col = "investment_score" if "investment_score" in diag_holdings.columns else "Sharpe_Ratio"
            top_conv = diag_holdings.sort_values(by=conv_col, ascending=False).head(3)
            st.dataframe(top_conv[["Symbol", conv_col, "Weight"]], hide_index=True, use_container_width=True)
            
        with col_diag3:
            st.markdown("**Risk Contributors (Highest Volatility)**")
            top_risk = diag_holdings.sort_values(by="Annual_Volatility", ascending=False).head(3)
            st.dataframe(top_risk[["Symbol", "Annual_Volatility", "Weight"]], hide_index=True, use_container_width=True)
            
    with tab5:
        st.markdown('<div class="section-header">🧠 AI Portfolio Strategist & Allocation Reports</div>', unsafe_allow_html=True)
        
        st.markdown(f"""
            <div class="outlook-card" style="border-left: 5px solid #00B0FF;">
                <h3 style="color: #00B0FF; margin-top: 0; font-size: 1.25rem;">🧠 AI Chief Portfolio Strategist Report</h3>
                <p style="font-size: 1.1rem; color: #F1F5F9; line-height: 1.6; margin-bottom: 0;">
                    The <strong>Balanced Portfolio</strong> currently offers the strongest risk-adjusted efficiency profile, yielding a Sharpe ratio of <strong>{p_summary[p_summary["Portfolio"] == "Balanced"].iloc[0]["Sharpe"]:.2f}</strong> with a moderate drawdown risk profile. 
                    The <strong>Conservative Portfolio</strong> delivers a robust Sharpe efficiency of <strong>{p_summary[p_summary["Portfolio"] == "Conservative"].iloc[0]["Sharpe"]:.2f}</strong>, successfully emphasizing capital preservation with an annual volatility of only <strong>{p_risk[p_risk["Portfolio"] == "Conservative"].iloc[0]["Volatility"]:.1%}</strong>. 
                    Meanwhile, the <strong>Aggressive Portfolio</strong> acts as the primary growth vehicle, exhibiting an expected return of <strong>{p_summary[p_summary["Portfolio"] == "Aggressive"].iloc[0]["Expected_Return"]:.1%}</strong>, but carrying a significantly larger drawdown volatility ceiling.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        c_report1, c_report2, c_report3 = st.columns(3)
        
        with c_report1:
            st.markdown("""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; min-height: 180px;">
                    <h4 style="color: #00E676; margin-top: 0; font-size: 1.1rem;">🛡️ Conservative Suitability</h4>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin-bottom: 0;">
                        Suitable for risk-averse investors, retirees, or short-to-medium-term capital preservation goals. Emphasis is on minimizing maximum drawdown risk and volatility.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        with c_report2:
            st.markdown("""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; min-height: 180px;">
                    <h4 style="color: #FFA000; margin-top: 0; font-size: 1.1rem;">⚖️ Balanced Suitability</h4>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin-bottom: 0;">
                        Suitable for the majority of medium-to-long-term retail and institutional investors. Offers optimized risk-adjusted returns by balancing defensive blue chips with cyclical growth exposure.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        with c_report3:
            st.markdown("""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; min-height: 180px;">
                    <h4 style="color: #FF3D00; margin-top: 0; font-size: 1.1rem;">🔥 Aggressive Suitability</h4>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin-bottom: 0;">
                        Suitable for growth-focused, high-risk-tolerance investors with long investment horizons. Expect higher short-term drawdown periods in exchange for market-beating returns.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        # Exporter console
        st.markdown("---")
        st.markdown('<div class="section-header">📥 Export Workstation Reports</div>', unsafe_allow_html=True)
        col_exp1, col_exp2, col_exp3 = st.columns(3)
        
        with col_exp1:
            sel_exp_port = st.selectbox("Select Portfolio to Export Holdings", ["Conservative", "Balanced", "Aggressive"], key="exp-holdings-select")
            exp_holdings_df = holdings_map[sel_exp_port]
            csv_holdings = exp_holdings_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=f"Download {sel_exp_port} Holdings (CSV)",
                data=csv_holdings,
                file_name=f"investiq_holdings_{sel_exp_port.lower()}.csv",
                mime="text/csv",
                key=f"download-holdings-{sel_exp_port.lower()}"
            )
            
        with col_exp2:
            csv_metrics = p_risk.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Risk Metrics Summary (CSV)",
                data=csv_metrics,
                file_name="investiq_portfolio_risk_metrics.csv",
                mime="text/csv",
                key="download-risk-metrics"
            )
            
        with col_exp3:
            csv_stress = stress_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Stress Test Results (CSV)",
                data=csv_stress,
                file_name="investiq_portfolio_stress_results.csv",
                mime="text/csv",
                key="download-stress-results"
            )

@st.cache_data
def load_risk_data():
    """Loads and caches risk scores and joins sector/recommendation data."""
    risk_df = pd.read_csv("data/processed/risk_scores.csv")
    master_df = pd.read_parquet("data/processed/investment_intelligence_master.parquet")
    rec_df = pd.read_csv("data/processed/master_recommendations.csv")
    
    symbol_to_sector = master_df.set_index("Symbol")["Sector"].to_dict()
    try:
        metadata = pd.read_csv("data/raw/stock_metadata.csv")
        symbol_to_name = metadata.set_index("Symbol")["Company Name"].to_dict()
    except Exception:
        symbol_to_name = {}
        
    risk_df["Sector"] = risk_df["Symbol"].map(symbol_to_sector).fillna("Other")
    risk_df["Company_Name"] = risk_df["Symbol"].map(symbol_to_name).fillna("N/A")
    
    symbol_to_rec = rec_df.set_index("Symbol")["Recommendation"].to_dict()
    symbol_to_inv_score = rec_df.set_index("Symbol")["investment_score"].to_dict()
    symbol_to_pred_ret = rec_df.set_index("Symbol")["Predicted_Return"].to_dict()
    symbol_to_reason = rec_df.set_index("Symbol")["Reason"].to_dict()
    
    risk_df["Recommendation"] = risk_df["Symbol"].map(symbol_to_rec).fillna("Hold")
    risk_df["Intelligence_Score"] = risk_df["Symbol"].map(symbol_to_inv_score).fillna(50.0)
    risk_df["Expected_Return"] = risk_df["Symbol"].map(symbol_to_pred_ret).fillna(0.0)
    risk_df["Reason"] = risk_df["Symbol"].map(symbol_to_reason).fillna("N/A")
    
    # Calculations (0-100)
    sharpe_norm = np.clip(risk_df["Sharpe"] / 1.5, 0, 1) * 100
    sortino_norm = np.clip(risk_df["Sortino"] / 2.0, 0, 1) * 100
    volatility_norm = (1.0 - np.clip(risk_df["Volatility"] / 0.5, 0, 1)) * 100
    drawdown_norm = (1.0 - np.clip(np.abs(risk_df["Max_Drawdown"]) / 0.4, 0, 1)) * 100
    
    risk_df["Risk_Quality_Score"] = (sharpe_norm + sortino_norm + volatility_norm + drawdown_norm) / 4.0
    risk_df["Defensive_Score"] = 0.4 * (100.0 - risk_df["Risk_Score"]) + 0.3 * drawdown_norm + 0.1 * volatility_norm + 0.2 * sharpe_norm
    
    expected_return_norm = np.clip(risk_df["Expected_Return"] / 0.3, 0, 1) * 100
    volatility_high = np.clip(risk_df["Volatility"] / 0.6, 0, 1) * 100
    beta_norm = np.clip(risk_df["Beta"] / 1.5, 0, 1) * 100
    risk_df["Aggression_Score"] = 0.3 * expected_return_norm + 0.3 * risk_df["Risk_Score"] + 0.2 * volatility_high + 0.2 * beta_norm
    
    risk_df["Risk_Efficiency_Score"] = np.clip((risk_df["Sharpe"] * 0.6 + risk_df["Sortino"] * 0.4) / 1.5, 0, 1) * 100
    
    return risk_df, master_df

def show_risk_intelligence_workstation():
    """Renders the Risk Intelligence Workstation containing risk ranking, factor models, opportunities, and analytics."""
    apply_custom_style()
    
    st.markdown('<div class="main-header">🛡️ Risk Intelligence Workstation</div>', unsafe_allow_html=True)
    st.markdown('<div class="subheader">Understand investment risk, downside exposure, market sensitivity and risk-adjusted opportunities.</div>', unsafe_allow_html=True)
    
    risk_df, master_df = load_risk_data()
    
    # 1. RISK OVERVIEW HUD
    avg_risk = risk_df["Risk_Score"].mean()
    min_risk_row = risk_df.loc[risk_df["Risk_Score"].idxmin()]
    max_risk_row = risk_df.loc[risk_df["Risk_Score"].idxmax()]
    avg_sharpe = risk_df["Sharpe"].mean()
    avg_drawdown = risk_df["Max_Drawdown"].mean()
    avg_volatility = risk_df["Volatility"].mean()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Average Risk Score</div>
                <div class="hud-value" style="color: #00B0FF;">{avg_risk:.1f} / 100</div>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Lowest Risk Stock</div>
                <div class="hud-value" style="color: #00E676;">{min_risk_row['Symbol']} ({min_risk_row['Risk_Score']:.1f})</div>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Highest Risk Stock</div>
                <div class="hud-value" style="color: #FF3D00;">{max_risk_row['Symbol']} ({max_risk_row['Risk_Score']:.1f})</div>
            </div>
        """, unsafe_allow_html=True)
        
    col4, col5, col6 = st.columns(3)
    with col4:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Average Sharpe Ratio</div>
                <div class="hud-value">{avg_sharpe:.2f}</div>
            </div>
        """, unsafe_allow_html=True)
    with col5:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Average Max Drawdown</div>
                <div class="hud-value" style="color: #FF3D00;">{avg_drawdown:.1%}</div>
            </div>
        """, unsafe_allow_html=True)
    with col6:
        st.markdown(f"""
            <div class="hud-card">
                <div class="hud-title">Average Volatility</div>
                <div class="hud-value">{avg_volatility:.1%}</div>
            </div>
        """, unsafe_allow_html=True)
        
    # TABS STRUCTURE
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "🏆 Risk Leaderboard", 
        "🛡️ Opportunities Desk", 
        "📊 Risk Analytics", 
        "🕵️ Factor Analysis", 
        "⚖️ Risk-Return Tradeoffs", 
        "🗺️ Sector Risk Heatmaps", 
        "🧠 AI Analyst & Reports"
    ])
    
    def format_leaderboard_df(df_to_show):
        df_fmt = df_to_show.copy()
        df_fmt["Max_Drawdown"] = df_fmt["Max_Drawdown"].map(lambda x: f"{x:.1%}")
        df_fmt["Volatility"] = df_fmt["Volatility"].map(lambda x: f"{x:.1%}")
        df_fmt["Risk_Score"] = df_fmt["Risk_Score"].map(lambda x: f"{x:.1f}")
        df_fmt["Sharpe"] = df_fmt["Sharpe"].map(lambda x: f"{x:.2f}")
        df_fmt["Sortino"] = df_fmt["Sortino"].map(lambda x: f"{x:.2f}")
        return df_fmt[["Symbol", "Company_Name", "Sector", "Risk_Score", "Sharpe", "Sortino", "Max_Drawdown", "Volatility", "Recommendation"]]

    with tab1:
        st.markdown('<div class="section-header">🏆 Risk Leaderboard rankings</div>', unsafe_allow_html=True)
        leader_tab1, leader_tab2, leader_tab3, leader_tab4, leader_tab5 = st.tabs([
            "Lowest Risk Stocks", 
            "Highest Risk Stocks", 
            "Best Sharpe Ratio", 
            "Best Sortino Ratio", 
            "Lowest Drawdown"
        ])
        
        with leader_tab1:
            low_risk = risk_df.sort_values(by="Risk_Score", ascending=True)
            st.dataframe(format_leaderboard_df(low_risk), hide_index=True, use_container_width=True)
            
        with leader_tab2:
            high_risk = risk_df.sort_values(by="Risk_Score", ascending=False)
            st.dataframe(format_leaderboard_df(high_risk), hide_index=True, use_container_width=True)
            
        with leader_tab3:
            best_sharpe = risk_df.sort_values(by="Sharpe", ascending=False)
            st.dataframe(format_leaderboard_df(best_sharpe), hide_index=True, use_container_width=True)
            
        with leader_tab4:
            best_sortino = risk_df.sort_values(by="Sortino", ascending=False)
            st.dataframe(format_leaderboard_df(best_sortino), hide_index=True, use_container_width=True)
            
        with leader_tab5:
            low_dd = risk_df.sort_values(by="Max_Drawdown", ascending=False)
            st.dataframe(format_leaderboard_df(low_dd), hide_index=True, use_container_width=True)
            
    with tab2:
        st.markdown('<div class="section-header">🛡️ Risk Opportunities Desk</div>', unsafe_allow_html=True)
        col_def, col_aggr = st.columns(2)
        
        with col_def:
            st.markdown("### 🛡️ Top Defensive Opportunities")
            st.markdown("Low Risk Score, High Sharpe Ratio, Low Drawdowns.")
            def_stocks = risk_df.sort_values(by="Defensive_Score", ascending=False).head(3)
            for idx, row in def_stocks.iterrows():
                symbol = row["Symbol"]
                ai_insight = master_df[master_df["Symbol"] == symbol]["AI_Investment_Insight"].values
                insight_text = ai_insight[0][:150] + "..." if len(ai_insight) > 0 else "Strong defensive profile with excellent volatility containment and high Sharpe stability."
                
                st.markdown(f"""
                    <div class="outlook-card" style="border-left: 5px solid #00E676; padding: 18px; margin-bottom: 12px;">
                        <h4 style="color: #00E676; margin: 0; font-size: 1.1rem;">{symbol} - {row['Company_Name']}</h4>
                        <p style="margin: 4px 0; font-size: 0.85rem; color: #94A3B8;">Sector: {row['Sector']} | Expected Return: {row['Expected_Return']:.1%}</p>
                        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 8px 0; font-size: 0.85rem;">
                            <div><strong>Defensive Score:</strong> <span style="color: #00E676; font-weight: bold;">{row['Defensive_Score']:.1f}</span></div>
                            <div><strong>Sharpe:</strong> {row['Sharpe']:.2f}</div>
                            <div><strong>Drawdown:</strong> {row['Max_Drawdown']:.1%}</div>
                        </div>
                        <p style="margin: 6px 0 0 0; font-size: 0.8rem; color: #E2E8F0; line-height: 1.4;">
                            <strong>AI Insight:</strong> {insight_text}
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                
        with col_aggr:
            st.markdown("### 🔥 Aggressive Opportunity List")
            st.markdown("High Expected Returns, Cyclical Momentum, Elevated Risk.")
            aggr_stocks = risk_df.sort_values(by="Aggression_Score", ascending=False).head(3)
            for idx, row in aggr_stocks.iterrows():
                st.markdown(f"""
                    <div class="outlook-card" style="border-left: 5px solid #FF3D00; padding: 18px; margin-bottom: 12px;">
                        <h4 style="color: #FF3D00; margin: 0; font-size: 1.1rem;">{row['Symbol']} - {row['Company_Name']}</h4>
                        <p style="margin: 4px 0; font-size: 0.85rem; color: #94A3B8;">Sector: {row['Sector']} | Expected Return: <span style="color: #FF3D00; font-weight: bold;">{row['Expected_Return']:.1%}</span></p>
                        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 8px 0; font-size: 0.85rem;">
                            <div><strong>Aggression Score:</strong> <span style="color: #FF3D00; font-weight: bold;">{row['Aggression_Score']:.1f}</span></div>
                            <div><strong>Volatility:</strong> {row['Volatility']:.1%}</div>
                            <div><strong>Beta:</strong> {row['Beta']:.2f}</div>
                        </div>
                        <p style="margin: 6px 0 0 0; font-size: 0.8rem; color: #E2E8F0; line-height: 1.4;">
                            <strong>Risk Category:</strong> {row['Risk_Category']} | <strong>Signal:</strong> {row['Recommendation']}
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                
    with tab3:
        st.markdown('<div class="section-header">📊 Risk Analytics & Distributions</div>', unsafe_allow_html=True)
        col_hist1, col_hist2 = st.columns(2)
        with col_hist1:
            fig_risk = px.histogram(risk_df, x="Risk_Score", nbins=15, title="Risk Score Distribution", color_discrete_sequence=["#00B0FF"])
            fig_risk.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=40), height=280
            )
            st.plotly_chart(fig_risk, use_container_width=True)
            
        with col_hist2:
            fig_vol = px.histogram(risk_df, x="Volatility", nbins=15, title="Annualized Volatility Distribution", color_discrete_sequence=["#FFA000"])
            fig_vol.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=40), height=280, xaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_vol, use_container_width=True)
            
        col_hist3, col_hist4 = st.columns(2)
        with col_hist3:
            fig_sh = px.histogram(risk_df, x="Sharpe", nbins=15, title="Sharpe Ratio Distribution", color_discrete_sequence=["#00E676"])
            fig_sh.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=40), height=280
            )
            st.plotly_chart(fig_sh, use_container_width=True)
            
        with col_hist4:
            fig_dd = px.histogram(risk_df, x="Max_Drawdown", nbins=15, title="Maximum Drawdown Distribution", color_discrete_sequence=["#FF3D00"])
            fig_dd.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=40), height=280, xaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_dd, use_container_width=True)
            
    with tab4:
        st.markdown('<div class="section-header">🕵️ Detailed Risk Profile & Factor Analysis</div>', unsafe_allow_html=True)
        selected_symbol = st.selectbox("Select Asset for Detailed Risk Profile", risk_df["Symbol"].unique())
        stock_row = risk_df[risk_df["Symbol"] == selected_symbol].iloc[0]
        
        st.markdown(f"### Detailed Risk Profile: {selected_symbol} - {stock_row['Company_Name']}")
        
        col_profile1, col_profile2 = st.columns(2)
        with col_profile1:
            st.markdown("**Downside & Volatility Factors**")
            downside_data = {
                "Annual Volatility": f"{stock_row['Volatility']:.1%}",
                "Sharpe Ratio": f"{stock_row['Sharpe']:.2f}",
                "Sortino Ratio": f"{stock_row['Sortino']:.2f}",
                "Maximum Drawdown": f"{stock_row['Max_Drawdown']:.1%}",
                "Value at Risk (VaR 95% Daily)": f"{stock_row['VaR_95']:.2%}",
                "Value at Risk (VaR 99% Daily)": f"{stock_row['VaR_99']:.2%}",
                "Conditional VaR (CVaR 95% Daily)": f"{stock_row['CVaR_95']:.2%}",
                "Conditional VaR (CVaR 99% Daily)": f"{stock_row['CVaR_99']:.2%}"
            }
            df_downside = pd.DataFrame(downside_data.items(), columns=["Metric Factor", "Value"])
            st.dataframe(df_downside, hide_index=True, use_container_width=True)
            
        with col_profile2:
            st.markdown("**Market Sensitivity & Regression Factors**")
            sensitivity_data = {
                "Beta Coefficient": f"{stock_row['Beta']:.2f}",
                "Alpha Intercept (Annual)": f"{stock_row['Alpha']:.1%}",
                "CAPM Expected Return": f"{stock_row['CAPM_Return']:.1%}",
                "Tracking Error": f"{stock_row['Tracking_Error']:.1%}",
                "Information Ratio": f"{stock_row['Information_Ratio']:.2f}",
                "Calmar Ratio": f"{stock_row['Calmar']:.2f}",
                "Computed Risk Quality Score": f"{stock_row['Risk_Quality_Score']:.1f} / 100",
                "Computed Defensive Score": f"{stock_row['Defensive_Score']:.1f} / 100",
            }
            df_sensitivity = pd.DataFrame(sensitivity_data.items(), columns=["Sensitivity Factor", "Value"])
            st.dataframe(df_sensitivity, hide_index=True, use_container_width=True)
            
    with tab5:
        st.markdown('<div class="section-header">⚖️ Risk-Return Tradeoffs</div>', unsafe_allow_html=True)
        col_sc1, col_sc2 = st.columns(2)
        
        with col_sc1:
            fig_trade1 = px.scatter(
                risk_df, x="Risk_Score", y="Expected_Return",
                color="Recommendation", size="Intelligence_Score", hover_name="Symbol",
                title="Expected Return vs Risk Score",
                labels={"Risk_Score": "Risk Score", "Expected_Return": "Expected Return"},
                color_discrete_map={"Buy": "#00E676", "Strong Buy": "#00B0FF", "Hold": "#FFA000", "Avoid": "#FF3D00", "Sell": "#FF3D00"}
            )
            fig_trade1.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=45, b=60), height=320,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5),
                yaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_trade1, use_container_width=True)
            
        with col_sc2:
            fig_trade2 = px.scatter(
                risk_df, x="Risk_Score", y="Sharpe",
                color="Recommendation", hover_name="Symbol",
                title="Sharpe Ratio vs Risk Score",
                labels={"Risk_Score": "Risk Score", "Sharpe": "Sharpe Ratio"},
                color_discrete_map={"Buy": "#00E676", "Strong Buy": "#00B0FF", "Hold": "#FFA000", "Avoid": "#FF3D00", "Sell": "#FF3D00"}
            )
            fig_trade2.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=45, b=60), height=320,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5)
            )
            st.plotly_chart(fig_trade2, use_container_width=True)
            
        col_sc3, col_sc4 = st.columns(2)
        with col_sc3:
            fig_trade3 = px.scatter(
                risk_df, x="Max_Drawdown", y="Expected_Return",
                color="Recommendation", hover_name="Symbol",
                title="Expected Return vs Maximum Drawdown",
                labels={"Max_Drawdown": "Max Drawdown", "Expected_Return": "Expected Return"},
                color_discrete_map={"Buy": "#00E676", "Strong Buy": "#00B0FF", "Hold": "#FFA000", "Avoid": "#FF3D00", "Sell": "#FF3D00"}
            )
            fig_trade3.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=45, b=60), height=320,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5),
                xaxis=dict(tickformat=".1%"), yaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_trade3, use_container_width=True)
            
        with col_sc4:
            fig_trade4 = px.scatter(
                risk_df, x="Volatility", y="Expected_Return",
                color="Recommendation", hover_name="Symbol",
                title="Expected Return vs Volatility",
                labels={"Volatility": "Annualized Volatility", "Expected_Return": "Expected Return"},
                color_discrete_map={"Buy": "#00E676", "Strong Buy": "#00B0FF", "Hold": "#FFA000", "Avoid": "#FF3D00", "Sell": "#FF3D00"}
            )
            fig_trade4.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=45, b=60), height=320,
                legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="center", x=0.5),
                xaxis=dict(tickformat=".1%"), yaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_trade4, use_container_width=True)
            
    with tab6:
        st.markdown('<div class="section-header">🗺️ Sector Risk Heatmaps & Profiles</div>', unsafe_allow_html=True)
        sector_grp = risk_df.groupby("Sector").agg({
            "Risk_Score": "mean",
            "Volatility": "mean",
            "Sharpe": "mean",
            "Max_Drawdown": "mean"
        }).reset_index().sort_values(by="Risk_Score", ascending=False)
        
        col_hm1, col_hm2 = st.columns(2)
        with col_hm1:
            fig_hm1 = px.bar(
                sector_grp, x="Sector", y="Risk_Score",
                title="Average Risk Score by Sector",
                color="Risk_Score", color_continuous_scale="Reds"
            )
            fig_hm1.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=60), height=300, coloraxis_showscale=False
            )
            st.plotly_chart(fig_hm1, use_container_width=True)
            
        with col_hm2:
            fig_hm2 = px.bar(
                sector_grp, x="Sector", y="Volatility",
                title="Average Volatility by Sector",
                color="Volatility", color_continuous_scale="Oranges"
            )
            fig_hm2.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=60), height=300, coloraxis_showscale=False,
                yaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_hm2, use_container_width=True)
            
        col_hm3, col_hm4 = st.columns(2)
        with col_hm3:
            fig_hm3 = px.bar(
                sector_grp, x="Sector", y="Sharpe",
                title="Average Sharpe Ratio by Sector",
                color="Sharpe", color_continuous_scale="Greens"
            )
            fig_hm3.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=60), height=300, coloraxis_showscale=False
            )
            st.plotly_chart(fig_hm3, use_container_width=True)
            
        with col_hm4:
            fig_hm4 = px.bar(
                sector_grp, x="Sector", y="Max_Drawdown",
                title="Average Maximum Drawdown by Sector",
                color="Max_Drawdown", color_continuous_scale="Purples_r"
            )
            fig_hm4.update_layout(
                template="plotly_dark", font_family="Outfit", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=10, r=10, t=40, b=60), height=300, coloraxis_showscale=False,
                yaxis=dict(tickformat=".1%")
            )
            st.plotly_chart(fig_hm4, use_container_width=True)
            
    with tab7:
        st.markdown('<div class="section-header">🧠 AI Risk Analyst Advisory Report</div>', unsafe_allow_html=True)
        lowest_risk_symbol = min_risk_row["Symbol"]
        highest_risk_symbol = max_risk_row["Symbol"]
        
        st.markdown(f"""
            <div class="outlook-card" style="border-left: 5px solid #00B0FF;">
                <h3 style="color: #00B0FF; margin-top: 0; font-size: 1.25rem;">🧠 Premium Risk Advisory & Assessment</h3>
                <p style="font-size: 1.05rem; color: #F1F5F9; line-height: 1.6; margin-bottom: 0;">
                    The market currently exhibits moderate risk conditions with average risk scores remaining within historical norms at <strong>{avg_risk:.1f} / 100</strong>. 
                    Volatility remains concentrated within expectations (universe average: <strong>{avg_volatility:.1%}</strong>), and downside drawdowns are well-managed.
                    Retirement or conservative investment strategies should prioritize <strong>{lowest_risk_symbol}</strong> (Lowest Risk Score: <strong>{min_risk_row['Risk_Score']:.1f}</strong>) and defensive Blue Chips. 
                    Conversely, growth mandates seeking risk-adjusted performance can focus on high Sharpe vehicles, while avoiding speculative plays in <strong>{highest_risk_symbol}</strong> which carries an elevated risk score of <strong>{max_risk_row['Risk_Score']:.1f}</strong> and drawdown profile.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        c_analyst1, c_analyst2 = st.columns(2)
        with c_analyst1:
            st.markdown("""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; min-height: 180px;">
                    <h4 style="color: #00E676; margin-top: 0; font-size: 1.1rem;">🛡️ Defensive Recommendation Context</h4>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin-bottom: 0;">
                        HINDUNILVR and NESTLEIND provide the strongest risk-adjusted opportunities. Sector allocation is stable, showing strong defensive consumer characteristics with robust maximum drawdown recovery behavior.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        with c_analyst2:
            st.markdown("""
                <div style="background: #1E293B; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 20px; min-height: 180px;">
                    <h4 style="color: #FF3D00; margin-top: 0; font-size: 1.1rem;">🔥 Aggressive & Beta Risk Caution</h4>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin-bottom: 0;">
                        VEDL and TATAMOTORS provide higher return potential but carry elevated risk. Metals and Automobiles show high beta factors (Beta > 1.2), indicating substantial volatility sensitivity.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        st.markdown("---")
        st.markdown('<div class="section-header">📥 Export Workstation Reports</div>', unsafe_allow_html=True)
        col_exp1, col_exp2, col_exp3, col_exp4 = st.columns(4)
        
        with col_exp1:
            rank_csv = risk_df.sort_values(by="Risk_Score")[["Symbol", "Company_Name", "Sector", "Risk_Score", "Sharpe", "Max_Drawdown", "Volatility", "Risk_Category", "Recommendation"]].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Risk Rankings (CSV)",
                data=rank_csv,
                file_name="investiq_risk_rankings.csv",
                mime="text/csv",
                key="download-risk-rankings"
            )
            
        with col_exp2:
            def_csv = risk_df.sort_values(by="Defensive_Score", ascending=False)[["Symbol", "Company_Name", "Sector", "Risk_Score", "Sharpe", "Max_Drawdown", "Defensive_Score", "Expected_Return"]].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Defensive Opportunities (CSV)",
                data=def_csv,
                file_name="investiq_defensive_opportunities.csv",
                mime="text/csv",
                key="download-defensive-opportunities"
            )
            
        with col_exp3:
            aggr_csv = risk_df.sort_values(by="Aggression_Score", ascending=False)[["Symbol", "Company_Name", "Sector", "Risk_Score", "Volatility", "Beta", "Aggression_Score", "Expected_Return"]].to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Aggressive Opportunities (CSV)",
                data=aggr_csv,
                file_name="investiq_aggressive_opportunities.csv",
                mime="text/csv",
                key="download-aggressive-opportunities"
            )
            
        with col_exp4:
            factors_csv = risk_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download All Risk Factors (CSV)",
                data=factors_csv,
                file_name="investiq_all_risk_factors.csv",
                mime="text/csv",
                key="download-all-risk-factors"
            )

# ----------------------------------------------------
# 5. Core Navigation Framework
# ----------------------------------------------------
pg = st.navigation({
    "Core Workstation": [
        st.Page(show_investment_intelligence_center, title="1. Investment Intelligence", icon="🎯", url_path="investment_intelligence"),
        st.Page(show_recommendation_center, title="2. Recommendation Center", icon="🎬", url_path="recommendation_center"),
        st.Page(show_historical_intelligence, title="3. Historical Intelligence", icon="📈", url_path="historical_intelligence"),
        st.Page(show_market_intelligence, title="4. Market Intelligence", icon="🌐", url_path="market_intelligence"),
        st.Page(show_portfolio_intelligence, title="5. Portfolio Intelligence", icon="💼", url_path="portfolio_intelligence"),
        st.Page(show_risk_intelligence_workstation, title="6. Risk Intelligence", icon="🛡️", url_path="risk_intelligence"),
        st.Page(show_recommendation_evolution_workstation, title="7. Recommendation Evolution", icon="🔄", url_path="recommendation_evolution"),
        st.Page(show_anomaly_intelligence_workstation, title="8. Anomaly Intelligence", icon="🚨", url_path="anomaly_intelligence"),
        st.Page(show_explainability_center, title="9. Explainability Center", icon="👁️", url_path="explainability_center"),
    ]
})

# Run the navigation page router
pg.run()
