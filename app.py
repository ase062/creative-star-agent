import streamlit as st
from 创意星脚本生成Agent import (
    CreativeStarAgent, Industry, Questionnaire, IndustryPlaybook
)

st.set_page_config(
    page_title="创意星 · 短视频脚本生成Agent",
    page_icon="🎬",
    layout="wide",
)

# ---------- 初始化 ----------
agent = CreativeStarAgent()

INDUSTRY_MAP = {
    "餐饮": Industry.CATERING,
    "服装": Industry.CLOTHING,
    "二手车": Industry.USED_CAR,
    "民宿": Industry.BNB,
    "通用": Industry.GENERAL,
}

# ---------- Sidebar 问卷 ----------
with st.sidebar:
    st.title("📋 问卷输入")
    st.caption("填写你的店铺信息，AI 帮你生成全套内容")

    industry_label = st.selectbox("行业", list(INDUSTRY_MAP.keys()))
    advantages = st.text_input("核心优势", placeholder="例如：食材新鲜，价格实惠")
    customer_group = st.text_input("目标客群", placeholder="例如：周边上班族和居民")
    shooting_capability = st.text_input("拍摄能力", placeholder="例如：手机拍摄，有一定剪辑基础")
    show_face = st.toggle("真人露脸", value=True)
    frequency = st.text_input("发布频率", placeholder="例如：每周3-4次")
    goal = st.text_input("运营目标", placeholder="例如：提升店铺知名度，增加客流量")
    positioning = st.text_input("店铺定位", placeholder="例如：社区良心餐馆")

    generate_btn = st.button("🚀 生成全部内容", type="primary", use_container_width=True)

# ---------- 构建问卷对象 ----------
@st.cache_data
def build_questionnaire(industry_label, advantages, customer_group, shooting_capability, show_face, frequency, goal, positioning):
    return Questionnaire(
        industry=INDUSTRY_MAP[industry_label],
        advantages=advantages or "品质优良，服务周到",
        customer_group=customer_group or "泛人群",
        shooting_capability=shooting_capability or "手机拍摄",
        show_face=show_face,
        frequency=frequency or "每周2-3次",
        goal=goal or "提升影响力",
        positioning=positioning or "品质商家",
    )

# ---------- 主界面 ----------
st.title("🎬 创意星 · 短视频脚本生成 Agent")
st.caption("上传问卷 → 一键生成账号资料 + 视频脚本 + 文案改写")

if generate_btn or "results" in st.session_state:
    q = build_questionnaire(industry_label, advantages, customer_group, shooting_capability, show_face, frequency, goal, positioning)

    if generate_btn or "results" not in st.session_state:
        profile = agent.generate_profile_suggestion(q)
        st.session_state["results"] = {
            "profile": profile,
            "q": q,
        }

    results = st.session_state["results"]
    profile = results["profile"]
    q = results["q"]

    tab1, tab2, tab3 = st.tabs(["📱 账号资料", "🎥 视频脚本", "✏️ 文案工坊"])

    # ===== Tab 1：账号资料 =====
    with tab1:
        st.subheader("账号装修建议")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("昵称", profile.nickname)
            st.info(f"**头像建议**\n\n{profile.avatar_suggestion}")
        with col2:
            st.metric("一句话定位", profile.one_line_positioning)
            st.success(f"**账号简介**\n\n{profile.bio}")

    # ===== Tab 2：视频脚本 =====
    with tab2:
        batch_size = st.slider("生成期数", 1, 10, 3)
        scripts = agent.generate_batch_scripts(q, batch_size)

        for i, script in enumerate(scripts):
            with st.expander(f"第 {i+1} 期：{script.title}", expanded=(i == 0)):
                st.markdown(f"**🔥 3秒钩子**")
                st.info(script.hook_3s)

                st.markdown(f"**📝 完整口播**")
                st.text_area("口播文案", script.full_script, height=150, key=f"script_{i}")

                st.markdown(f"**📷 拍摄要点**")
                cols = st.columns(3)
                for j, pt in enumerate(script.shooting_points):
                    with cols[j % 3]:
                        st.markdown(f"- {pt}")

                if script.storyboards:
                    st.markdown(f"**🎬 分镜**")
                    st.markdown("  →  ".join(script.storyboards))

    # ===== Tab 3：文案工坊 =====
    with tab3:
        st.subheader("一键改写")
        st.caption("选择要改写的原始脚本，然后勾选改写方向")

        col_left, col_right = st.columns([2, 1])
        with col_left:
            input_script_text = st.text_area(
                "原始脚本",
                value=scripts[0].full_script if 'scripts' in dir() else "",
                height=180,
                key="rewrite_input",
            )
        with col_right:
            st.markdown("**改写方向**")
            shorten = st.checkbox("更短", value=False)
            contrast = st.checkbox("加反差", value=False)
            off_work = st.checkbox("强调下班场景", value=False)

        if st.button("⚡ 一键改写", type="primary"):
            direction_parts = []
            if shorten: direction_parts.append("更短")
            if contrast: direction_parts.append("加反差")
            if off_work: direction_parts.append("强调下班场景")

            if direction_parts:
                from dataclasses import dataclass
                from 创意星脚本生成Agent import VideoScript

                tmp = VideoScript(
                    title="原始脚本", hook_3s="",
                    full_script=input_script_text, shooting_points=[],
                )
                direction_str = "/".join(direction_parts)
                rewritten = agent.rewrite_script(tmp, direction_str)

                st.markdown("**✨ 改写结果**")
                st.success(rewritten.full_script)
                st.caption(f"改写方向：{direction_str} | 字数：{len(rewritten.full_script)}")
            else:
                st.warning("请至少选择一个改写方向")

else:
    st.info("👈 请在左侧填写问卷，然后点击「生成全部内容」")

# ---------- Footer ----------
st.divider()
st.caption("创意星 Agent · 短视频脚本自动生成 | Powered by Streamlit")
