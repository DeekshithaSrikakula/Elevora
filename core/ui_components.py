"""
ELEVORA - Professional UI Component Library
Reusable HTML/CSS component renderers for modern SaaS aesthetics.
"""

import streamlit as st

def render_top_header(title: str, subtitle: str = "", badge: str = None, badge_type: str = "primary"):
    """Renders a sleek SaaS module banner with title, subtitle, and status badge."""
    badge_html = f"<span class='elevora-badge badge-{badge_type}'>{badge}</span>" if badge else ""
    st.markdown(f"""
    <div class='module-header'>
        <div style='display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 12px;'>
            <div>
                <h2 style='margin: 0; font-size: 26px; color: #142B4A;'>{title}</h2>
                {f"<p style='color: #64748B; font-size: 14px; margin: 6px 0 0 0;'>{subtitle}</p>" if subtitle else ""}
            </div>
            <div>
                {badge_html}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_metric_card(title: str, value: str, subtitle: str = "", icon: str = "📈", color: str = "#142B4A"):
    """Renders a polished SaaS metric card."""
    st.markdown(f"""
    <div class='elevora-metric-box'>
        <div style='display: flex; justify-content: space-between; align-items: flex-start;'>
            <div class='elevora-metric-title'>{title}</div>
            <span style='font-size: 20px;'>{icon}</span>
        </div>
        <div class='elevora-metric-value' style='color: {color};'>{value}</div>
        <div class='elevora-metric-subtitle'>{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

def render_score_ring(score: int, max_score: int = 100, label: str = "ATS Score", tier: str = "Ready"):
    """Renders an elegant circular radial score indicator with color transitions."""
    pct = max(0, min(100, int((score / max_score) * 100)))
    
    # Color logic
    if pct >= 80:
        stroke_color = "#10B981" # Emerald
        badge_class = "badge-success"
    elif pct >= 65:
        stroke_color = "#356AE6" # Royal Blue
        badge_class = "badge-primary"
    elif pct >= 50:
        stroke_color = "#F59E0B" # Amber
        badge_class = "badge-warning"
    else:
        stroke_color = "#EF4444" # Coral Red
        badge_class = "badge-danger"

    # SVG circular progress
    radius = 54
    circumference = 2 * 3.14159 * radius
    stroke_dashoffset = circumference - (pct / 100) * circumference

    st.markdown(f"""
    <div class='elevora-card' style='text-align: center; padding: 24px;'>
        <div style='position: relative; width: 140px; height: 140px; margin: 0 auto 12px auto;'>
            <svg width='140' height='140' style='transform: rotate(-90deg);'>
                <circle cx='70' cy='70' r='{radius}' stroke='#E2E8F0' stroke-width='10' fill='transparent' />
                <circle cx='70' cy='70' r='{radius}' stroke='{stroke_color}' stroke-width='10' fill='transparent'
                    stroke-dasharray='{circumference}' stroke-dashoffset='{stroke_dashoffset}'
                    stroke-linecap='round' style='transition: stroke-dashoffset 0.8s ease;' />
            </svg>
            <div style='position: absolute; top: 0; left: 0; width: 140px; height: 140px; display: flex; flex-direction: column; align-items: center; justify-content: center;'>
                <span style='font-size: 32px; font-weight: 800; color: #142B4A; line-height: 1;'>{score}</span>
                <span style='font-size: 11px; color: #64748B; font-weight: 600; text-transform: uppercase;'>/{max_score}</span>
            </div>
        </div>
        <div style='font-size: 13px; font-weight: 700; color: #142B4A; margin-bottom: 6px;'>{label}</div>
        <span class='elevora-badge {badge_class}' style='font-size: 12px;'>{tier}</span>
    </div>
    """, unsafe_allow_html=True)

def render_skill_badges(skills: list, badge_type: str = "primary", prefix: str = ""):
    """Renders categorized skill pills."""
    if not skills:
        st.caption("None detected.")
        return
    
    html_badges = []
    for s in skills:
        title_str = s.title() if isinstance(s, str) else str(s)
        html_badges.append(
            f"<span class='elevora-badge badge-{badge_type}' style='margin: 3px 4px; font-size: 12px;'>{prefix}{title_str}</span>"
        )
    st.markdown(" ".join(html_badges), unsafe_allow_html=True)

def render_step_progress(current_step: int, total_steps: int = 4, step_labels: list = None):
    """Renders a clean progress stepper for multi-step flows."""
    if not step_labels:
        step_labels = [f"Step {i+1}" for i in range(total_steps)]

    steps_html = "<div class='step-container'>"
    for idx, label in enumerate(step_labels):
        step_num = idx + 1
        if step_num < current_step:
            cls = "completed"
            content = "✓"
        elif step_num == current_step:
            cls = "active"
            content = str(step_num)
        else:
            cls = ""
            content = str(step_num)

        steps_html += f"""
        <div class='step-item'>
            <div class='step-circle {cls}'>{content}</div>
            <div style='font-size: 12px; font-weight: {'700' if step_num == current_step else '500'}; color: {'#142B4A' if step_num == current_step else '#64748B'};'>{label}</div>
        </div>
        """
    steps_html += "</div>"
    st.markdown(steps_html, unsafe_allow_html=True)
