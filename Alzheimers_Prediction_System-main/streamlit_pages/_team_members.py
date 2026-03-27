from config import TEAM_MEMBERS, EMOJI
import streamlit as st

def team_members():
    st.markdown(
        "<h1 style='text-align:center;'>Meet our dedicated team members</h1>",
        unsafe_allow_html=True
    )
    st.markdown("<br><br>", unsafe_allow_html=True)

    # ---------------- TOP ROW ----------------
    t_left, t_mid, t_right = st.columns([1, 1, 1])

    with t_left:
        st.markdown(
            f"""
            <a href="{TEAM_MEMBERS[0]['links'][0]}" target="_blank" style="text-decoration: none;">
                <div class='team-member'>
                    <h3 style="color: #ffffff !important; margin: 0; padding: 0;">{TEAM_MEMBERS[0]['name']}</h3>
                    <p style="color: #ffffff !important; margin-top: 8px; text-align: center;">{TEAM_MEMBERS[0]['role']}</p>
                </div>
            </a>
            """,
            unsafe_allow_html=True
        )

    with t_mid:
        st.empty()

    with t_right:
        st.markdown(
            f"""
            <a href="{TEAM_MEMBERS[1]['links'][0]}" target="_blank" style="text-decoration: none;">
                <div class='team-member'>
                    <h3 style="color: #ffffff !important; margin: 0; padding: 0;">{TEAM_MEMBERS[1]['name']}</h3>
                    <p style="color: #ffffff !important; margin-top: 8px; text-align: center;">{TEAM_MEMBERS[1]['role']}</p>
                </div>
            </a>
            """,
            unsafe_allow_html=True
        )

    # ---------------- CENTER IMAGE ----------------
    st.markdown("<br>", unsafe_allow_html=True)
    mid_col = st.columns([1, 1, 1])
    with mid_col[1]:
        st.image(EMOJI, width='content')

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- BOTTOM ROW ----------------
    b_left, b_mid, b_right = st.columns([1, 1, 1])

    with b_left:
        st.markdown(
            f"""
            <a href="{TEAM_MEMBERS[2]['links'][0]}" target="_blank" style="text-decoration: none;">
                <div class='team-member'>
                    <h3 style="color: #ffffff !important; margin: 0; padding: 0;">{TEAM_MEMBERS[2]['name']}</h3>
                    <p style="color: #ffffff !important; margin-top: 8px; text-align: center;">{TEAM_MEMBERS[2]['role']}</p>
                </div>
            </a>
            """,
            unsafe_allow_html=True
        )

    with b_mid:
        st.empty()

    with b_right:
        st.markdown(
            f"""
            <a href="{TEAM_MEMBERS[3]['links'][0]}" target="_blank" style="text-decoration: none;">
                <div class='team-member'>
                    <h3 style="color: #ffffff !important; margin: 0; padding: 0;">{TEAM_MEMBERS[3]['name']}</h3>
                    <p style="color: #ffffff !important; margin-top: 8px; text-align: center;">{TEAM_MEMBERS[3]['role']}</p>
                </div>
            </a>
            """,
            unsafe_allow_html=True
        )
