import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Classroom · Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS  — Pinterest warm editorial
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=DM+Sans:wght@300;400;500&family=DM+Mono:wght@400;500&display=swap');

/* ════ ROOT ════ */
:root {
    --cream:      #faf7f2;
    --warm:       #f5ede0;
    --blush:      #e8c4a0;
    --terracotta: #c1714f;
    --rust:       #a84d2f;
    --sage:       #7a9e87;
    --forest:     #3d6b52;
    --charcoal:   #2c2c2c;
    --muted:      #8a7f74;
    --card-bg:    #ffffff;
    --border:     #e8ddd4;
}

/* ════ BODY ════ */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--cream) !important;
    color: var(--charcoal);
}
.stApp {
    background: var(--cream) !important;
}

/* ════ SIDEBAR ════ */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #3d2f26 0%, #2c1f18 100%) !important;
    border-right: none;
}
[data-testid="stSidebar"] * { color: #e8ddd4 !important; }
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] .stMarkdown h2 {
    color: var(--blush) !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 1.1rem !important;
    letter-spacing: 0.02em;
    border-bottom: 1px solid rgba(232,196,160,0.2);
    padding-bottom: 0.5rem;
    margin-bottom: 1rem;
}
[data-testid="stSidebar"] label {
    color: #c4b5a8 !important;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

/* ════ HERO ════ */
.hero {
    background: linear-gradient(135deg, #3d2f26 0%, #c1714f 60%, #e8a87c 100%);
    border-radius: 24px;
    padding: 3rem 3rem 2.5rem;
    margin-bottom: 2.5rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(255,255,255,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 30%;
    width: 180px; height: 180px;
    background: radial-gradient(circle, rgba(255,255,255,0.06) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.65);
    margin-bottom: 0.6rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    font-weight: 700;
    color: #fff;
    line-height: 1.15;
    margin: 0 0 0.5rem 0;
}
.hero-title em {
    font-style: italic;
    color: #fce4cc;
}
.hero-sub {
    color: rgba(255,255,255,0.7);
    font-size: 0.92rem;
    font-weight: 300;
    letter-spacing: 0.02em;
    margin: 0;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    color: #fff;
    border-radius: 100px;
    padding: 0.3rem 1rem;
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-top: 1.2rem;
    backdrop-filter: blur(8px);
}

/* ════ METRIC CARDS ════ */
[data-testid="stMetric"] {
    background: var(--card-bg) !important;
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.4rem 1.6rem !important;
    box-shadow: 0 2px 20px rgba(60,40,28,0.07);
    transition: transform 0.2s, box-shadow 0.2s;
    position: relative;
    overflow: hidden;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 32px rgba(193,113,79,0.18);
}
[data-testid="stMetric"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--terracotta), var(--blush));
    border-radius: 20px 20px 0 0;
}
[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    font-weight: 500 !important;
}
[data-testid="stMetricValue"] {
    color: var(--charcoal) !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 2.2rem !important;
    font-weight: 700 !important;
}

/* ════ SECTION LABELS ════ */
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--terracotta);
    margin: 2.2rem 0 0.3rem 0;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--charcoal);
    margin: 0 0 1.2rem 0;
    line-height: 1.2;
}

/* ════ DATAFRAME ════ */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    overflow: hidden !important;
    box-shadow: 0 2px 12px rgba(60,40,28,0.05) !important;
}
[data-testid="stDataFrame"] thead th {
    background: var(--warm) !important;
    color: var(--muted) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

/* ════ TABS ════ */
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    background: var(--warm);
    border-radius: 14px;
    padding: 5px;
    border: 1px solid var(--border);
    width: fit-content;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    color: var(--muted);
    font-size: 0.83rem;
    font-weight: 500;
    padding: 0.45rem 1.2rem;
    transition: all 0.2s;
}
.stTabs [aria-selected="true"] {
    background: var(--terracotta) !important;
    color: #fff !important;
    box-shadow: 0 2px 10px rgba(193,113,79,0.35) !important;
}

/* ════ INSIGHT CARD ════ */
.insight-card {
    background: linear-gradient(135deg, #f0ede8, #faf7f2);
    border: 1px solid var(--border);
    border-left: 4px solid var(--sage);
    border-radius: 14px;
    padding: 1rem 1.4rem;
    margin: 1rem 0;
    font-size: 0.88rem;
    color: var(--charcoal);
}
.insight-card .tag {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--sage);
    font-weight: 600;
    display: block;
    margin-bottom: 0.3rem;
}

/* ════ RANKING ROWS ════ */
.rank-row {
    display: flex;
    align-items: center;
    gap: 1rem;
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.75rem 1.1rem;
    margin-bottom: 0.5rem;
    transition: box-shadow 0.2s;
}
.rank-row:hover { box-shadow: 0 4px 16px rgba(193,113,79,0.12); }

/* ════ SIDEBAR STAT PILLS ════ */
.stat-pill {
    background: rgba(232,196,160,0.12);
    border: 1px solid rgba(232,196,160,0.25);
    border-radius: 10px;
    padding: 0.6rem 1rem;
    margin-bottom: 0.5rem;
    font-size: 0.82rem;
    color: #e8ddd4;
}
.stat-pill strong {
    color: var(--blush);
    font-family: 'DM Mono', monospace;
    font-size: 1.1rem;
    display: block;
    margin-bottom: 0.1rem;
}

/* ════ FOOTER ════ */
.footer {
    text-align: center;
    color: var(--muted);
    font-size: 0.75rem;
    margin-top: 4rem;
    padding-top: 1.5rem;
    border-top: 1px solid var(--border);
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PLOTLY THEME
# ─────────────────────────────────────────────
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color="#8a7f74", size=12),
    xaxis=dict(gridcolor="rgba(200,185,170,0.3)", linecolor="rgba(200,185,170,0.4)",
               tickfont=dict(color="#8a7f74"), showgrid=True),
    yaxis=dict(gridcolor="rgba(200,185,170,0.3)", linecolor="rgba(200,185,170,0.4)",
               tickfont=dict(color="#8a7f74"), showgrid=True),
    margin=dict(l=10, r=10, t=30, b=10),
    hoverlabel=dict(bgcolor="#3d2f26", font_color="#faf7f2", bordercolor="#c1714f"),
)
EMOTION_COLORS = {
    "happy":    "#7a9e87",
    "neutral":  "#c4b5a8",
    "sad":      "#6b8ea6",
    "angry":    "#c1714f",
    "surprised":"#e8a87c",
    "fearful":  "#a87ca0",
    "disgusted":"#8a9e7a",
}

# ─────────────────────────────────────────────
#  FILE PATHS & LOAD
# ─────────────────────────────────────────────
ATTENDANCE_FILE = "attendance.csv"
EMOTION_FILE    = "emotion_log.csv"

attendance = pd.DataFrame(columns=["Name", "Time"])
emotion    = pd.DataFrame(columns=["Name", "Emotion", "Score", "Time"])

if os.path.exists(ATTENDANCE_FILE):
    attendance = pd.read_csv(ATTENDANCE_FILE)
    attendance.columns = [col.strip() for col in attendance.columns]
    attendance["Time"] = pd.to_datetime(attendance["Time"], errors="coerce")

if os.path.exists(EMOTION_FILE):
    emotion = pd.read_csv(EMOTION_FILE, on_bad_lines="skip")
    emotion.columns = ["Name", "Emotion", "Score", "Time"]
    emotion["Time"] = pd.to_datetime(emotion["Time"], errors="coerce")

# ─────────────────────────────────────────────
#  HERO
# ─────────────────────────────────────────────
today_str = datetime.now().strftime("%A, %d %B %Y")
st.markdown(f"""
<div class="hero">
    <p class="hero-eyebrow">📍 Minor Project · Smart Classroom System</p>
    <h1 class="hero-title">Classroom <em>Intelligence</em><br>Dashboard</h1>
    <p class="hero-sub">Real-time facial recognition · emotion analytics · attendance insights</p>
    <span class="hero-badge">📅 {today_str}</span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
st.sidebar.markdown("## Filters & Overview")

if not attendance.empty:
    min_date = attendance["Time"].dropna().min()
    max_date = attendance["Time"].dropna().max()
    start_date, end_date = st.sidebar.date_input("Date Range", [min_date, max_date])
    filtered_attendance = attendance[
        (attendance["Time"].dt.date >= start_date) &
        (attendance["Time"].dt.date <= end_date)
    ]
else:
    filtered_attendance = attendance

st.sidebar.markdown("---")
st.sidebar.markdown("**Quick Stats**")
n_students = filtered_attendance["Name"].nunique()
n_entries  = len(filtered_attendance)
n_emotions = len(emotion) if not emotion.empty else 0

st.sidebar.markdown(f"""
<div class="stat-pill"><strong>{n_students}</strong>Students Present</div>
<div class="stat-pill"><strong>{n_entries}</strong>Total Check-ins</div>
<div class="stat-pill"><strong>{n_emotions}</strong>Emotion Records</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
emotion_filter = []
if not emotion.empty:
    all_emotions = emotion["Emotion"].unique().tolist()
    st.sidebar.markdown("**Filter Emotions**")
    emotion_filter = st.sidebar.multiselect("Select emotions", options=all_emotions, default=all_emotions)

st.sidebar.markdown("""
<div style='color:rgba(200,185,170,0.4);font-size:0.7rem;margin-top:2rem;
            font-family:monospace;letter-spacing:0.08em;'>
    AUTO-REFRESH WHEN CSV UPDATES
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  METRICS ROW
# ─────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("👨‍🎓 Students Present", filtered_attendance["Name"].nunique())
c2.metric("📌 Total Check-ins",   len(filtered_attendance))

if not emotion.empty:
    c3.metric("💡 Avg Engagement", f"{emotion['Score'].mean():.1f}%")
else:
    c3.metric("💡 Avg Engagement", "N/A")

latest = str(filtered_attendance["Time"].max())[:16] if not filtered_attendance.empty else "N/A"
c4.metric("🕐 Last Entry", latest)

st.markdown("<div style='margin-top:1.5rem'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["  🗓 Attendance  ", "  😊 Emotions  ", "  🏆 Leaderboard  "])

# ══════════════════════════════════════════════
#  TAB 1 · ATTENDANCE
# ══════════════════════════════════════════════
with tab1:
    col_l, col_r = st.columns([1.1, 1], gap="large")

    with col_l:
        st.markdown('<p class="section-label">Overview</p>', unsafe_allow_html=True)
        st.markdown('<p class="section-title">Who showed up today?</p>', unsafe_allow_html=True)

        if not filtered_attendance.empty:
            count_df = filtered_attendance["Name"].value_counts().reset_index()
            count_df.columns = ["Student", "Count"]

            fig_bar = px.bar(
                count_df, x="Count", y="Student", orientation="h",
                color="Count",
                color_continuous_scale=[[0,"#f5ede0"],[0.4,"#e8a87c"],[1,"#a84d2f"]],
                text="Count",
            )
            fig_bar.update_traces(textposition="outside", marker_line_width=0,
                                  textfont=dict(color="#2c2c2c", size=11))
            fig_bar.update_layout(
                **CHART_LAYOUT,
                height=max(300, len(count_df)*46),
                showlegend=False, coloraxis_showscale=False,
            )
            fig_bar.update_yaxes(
                autorange="reversed",
                gridcolor="rgba(200,185,170,0.2)",
                tickfont=dict(color="#2c2c2c", size=12),
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.warning("No attendance data in selected range.")

    with col_r:
        st.markdown('<p class="section-label">Trend</p>', unsafe_allow_html=True)
        st.markdown('<p class="section-title">Daily attendance flow</p>', unsafe_allow_html=True)

        if not filtered_attendance.empty:
            trend = filtered_attendance.copy()
            trend["Date"] = trend["Time"].dt.date
            trend_df = trend.groupby("Date").size().reset_index(name="Count")

            fig_area = go.Figure()
            fig_area.add_trace(go.Scatter(
                x=trend_df["Date"], y=trend_df["Count"],
                mode="lines+markers",
                line=dict(color="#c1714f", width=3, shape="spline"),
                marker=dict(color="#a84d2f", size=8, line=dict(color="#fff", width=2)),
                fill="tozeroy",
                fillcolor="rgba(193,113,79,0.12)",
                hovertemplate="<b>%{x}</b><br>%{y} students<extra></extra>",
            ))
            fig_area.update_layout(**CHART_LAYOUT, height=300, showlegend=False)
            st.plotly_chart(fig_area, use_container_width=True)

            if len(trend_df) > 1:
                peak = trend_df.loc[trend_df["Count"].idxmax()]
                st.markdown(f"""
                <div class="insight-card">
                    <span class="tag">📈 Auto Insight</span>
                    Peak attendance was on <strong>{peak['Date']}</strong>
                    with <strong>{int(peak['Count'])}</strong> check-ins recorded.
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("No trend data.")

    st.markdown('<p class="section-label" style="margin-top:2rem">Records</p>', unsafe_allow_html=True)
    st.markdown('<p class="section-title">Full Attendance Log</p>', unsafe_allow_html=True)
    st.dataframe(
        filtered_attendance.sort_values("Time", ascending=False).reset_index(drop=True),
        use_container_width=True, height=240,
    )

# ══════════════════════════════════════════════
#  TAB 2 · EMOTIONS
# ══════════════════════════════════════════════
with tab2:
    if not emotion.empty:
        filtered_emotion = emotion[emotion["Emotion"].isin(emotion_filter)] if emotion_filter else emotion

        col_e1, col_e2 = st.columns([1, 1.2], gap="large")

        with col_e1:
            st.markdown('<p class="section-label">Distribution</p>', unsafe_allow_html=True)
            st.markdown('<p class="section-title">How is the class feeling?</p>', unsafe_allow_html=True)

            emo_counts = filtered_emotion["Emotion"].value_counts().reset_index()
            emo_counts.columns = ["Emotion", "Count"]
            colors = [EMOTION_COLORS.get(e.lower(), "#c4b5a8") for e in emo_counts["Emotion"]]

            fig_donut = go.Figure(go.Pie(
                labels=emo_counts["Emotion"], values=emo_counts["Count"],
                hole=0.6,
                marker=dict(colors=colors, line=dict(color="#faf7f2", width=3)),
                textposition="outside",
                textfont=dict(size=12, color="#2c2c2c"),
                hovertemplate="<b>%{label}</b><br>%{value} times · %{percent}<extra></extra>",
            ))
            fig_donut.add_annotation(
                text=f"<b>{len(filtered_emotion)}</b><br>records",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="#2c2c2c", family="Playfair Display"),
            )
            fig_donut.update_layout(**CHART_LAYOUT, showlegend=True,
                legend=dict(orientation="v", x=1.02, y=0.5,
                            font=dict(color="#2c2c2c", size=11)),
                height=360)
            st.plotly_chart(fig_donut, use_container_width=True)

        with col_e2:
            st.markdown('<p class="section-label">Engagement Scores</p>', unsafe_allow_html=True)
            st.markdown('<p class="section-title">Student engagement levels</p>', unsafe_allow_html=True)

            engagement = filtered_emotion.groupby("Name")["Score"].mean().reset_index()
            engagement.columns = ["Student", "Avg Score"]
            engagement = engagement.sort_values("Avg Score", ascending=False)
            engagement["Color"] = engagement["Avg Score"].apply(
                lambda s: "#7a9e87" if s >= 60 else ("#e8a87c" if s >= 40 else "#c1714f")
            )

            fig_eng = go.Figure()
            for _, row in engagement.iterrows():
                fig_eng.add_trace(go.Bar(
                    x=[row["Student"]], y=[row["Avg Score"]],
                    marker_color=row["Color"], marker_line_width=0,
                    text=f"{row['Avg Score']:.1f}", textposition="outside",
                    name=row["Student"],
                    hovertemplate=f"<b>{row['Student']}</b><br>Score: {row['Avg Score']:.1f}<extra></extra>",
                ))
            fig_eng.add_hline(y=40, line_dash="dot", line_color="#c1714f",
                annotation_text="Threshold (40)", annotation_font_color="#c1714f",
                annotation_font_size=10)
            fig_eng.update_layout(**CHART_LAYOUT, showlegend=False, height=360)
            fig_eng.update_yaxes(range=[0, 115], gridcolor="rgba(200,185,170,0.3)")
            st.plotly_chart(fig_eng, use_container_width=True)

        # Emotion timeline scatter
        if not filtered_emotion["Time"].dropna().empty:
            st.markdown('<p class="section-label">Timeline</p>', unsafe_allow_html=True)
            st.markdown('<p class="section-title">Emotion pattern across the session</p>', unsafe_allow_html=True)

            emo_time = filtered_emotion.dropna(subset=["Time"]).copy()
            emo_time["Minute"] = emo_time["Time"].dt.floor("5min")
            timeline = emo_time.groupby(["Minute","Emotion"]).size().reset_index(name="Count")

            fig_tl = px.scatter(
                timeline, x="Minute", y="Emotion",
                size="Count", color="Emotion",
                color_discrete_map=EMOTION_COLORS, size_max=28,
            )
            fig_tl.update_layout(**CHART_LAYOUT, height=280, showlegend=False)
            st.plotly_chart(fig_tl, use_container_width=True)

        # Alerts
        st.markdown('<p class="section-label">Alerts</p>', unsafe_allow_html=True)
        st.markdown('<p class="section-title">Low engagement flagged</p>', unsafe_allow_html=True)

        eng_map = emotion.groupby("Name")["Score"].mean()
        low = eng_map[eng_map < 40]
        if not low.empty:
            low_df = low.reset_index()
            low_df.columns = ["Student", "Avg Score"]
            low_df["Avg Score"] = low_df["Avg Score"].round(2)
            low_df["Status"] = "⚠️ Needs Attention"
            st.error(f"**{len(low)} student(s)** below engagement threshold (score < 40)")
            st.dataframe(low_df, use_container_width=True)
        else:
            st.success("✅ All students are well-engaged — no alerts to show.")

    else:
        st.markdown("""
        <div class="insight-card" style="border-left-color:#e8a87c;margin-top:2rem">
            <span class="tag">ℹ️ Status</span>
            Emotion log isn't available yet. Run the emotion detector module to populate this tab.
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════
#  TAB 3 · LEADERBOARD
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<p class="section-label">Leaderboard</p>', unsafe_allow_html=True)
    st.markdown('<p class="section-title">Top students by attendance</p>', unsafe_allow_html=True)

    if not filtered_attendance.empty:
        ranking = filtered_attendance["Name"].value_counts().reset_index()
        ranking.columns = ["Student", "Sessions"]

        medals = ["🥇","🥈","🥉"]
        rows_html = ""
        for i, row in ranking.iterrows():
            medal   = medals[i] if i < 3 else f"#{i+1}"
            bar_pct = int((row["Sessions"] / ranking["Sessions"].max()) * 100)
            rows_html += f"""
            <div class="rank-row">
                <div style="font-size:1.5rem;width:2.2rem;text-align:center">{medal}</div>
                <div style="flex:1">
                    <div style="font-family:'Playfair Display',serif;font-weight:600;
                                color:#2c2c2c;font-size:1rem">{row['Student']}</div>
                    <div style="background:#f5ede0;border-radius:100px;height:6px;
                                margin-top:0.35rem;overflow:hidden">
                        <div style="background:linear-gradient(90deg,#c1714f,#e8a87c);
                                    height:100%;width:{bar_pct}%;border-radius:100px"></div>
                    </div>
                </div>
                <div style="font-family:'DM Mono',monospace;font-size:1rem;
                            color:#c1714f;font-weight:600">{row['Sessions']}</div>
            </div>
            """
        st.markdown(rows_html, unsafe_allow_html=True)

        # Attendance vs Engagement scatter
        if not emotion.empty:
            st.markdown('<p class="section-label" style="margin-top:2.5rem">Combined View</p>', unsafe_allow_html=True)
            st.markdown('<p class="section-title">Attendance vs. Engagement</p>', unsafe_allow_html=True)

            eng_avg  = emotion.groupby("Name")["Score"].mean().reset_index()
            eng_avg.columns = ["Student","Avg Engagement"]
            combined = ranking.merge(eng_avg, on="Student", how="inner")

            fig_sc = px.scatter(
                combined, x="Sessions", y="Avg Engagement",
                text="Student", size=[30]*len(combined),
                color="Avg Engagement",
                color_continuous_scale=[[0,"#c1714f"],[0.5,"#e8a87c"],[1,"#7a9e87"]],
            )
            fig_sc.update_traces(
                textposition="top center",
                textfont=dict(color="#2c2c2c", size=11),
                marker=dict(line=dict(color="#fff", width=2)),
            )
            fig_sc.add_hline(y=40, line_dash="dot", line_color="#c1714f",
                annotation_text="Engagement floor", annotation_font_size=10)
            fig_sc.update_layout(
                **CHART_LAYOUT, height=380,
                showlegend=False, coloraxis_showscale=False,
                xaxis_title="Sessions Attended",
                yaxis_title="Avg Engagement Score",
            )
            st.plotly_chart(fig_sc, use_container_width=True)
    else:
        st.warning("No data to build leaderboard.")

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div class="footer">
    SMART CLASSROOM ANALYTICS &nbsp;·&nbsp; FACIAL RECOGNITION + EMOTION AI
    &nbsp;·&nbsp; AUTO-REFRESHES WITH CSV DATA
</div>
""", unsafe_allow_html=True)