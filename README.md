# 创意星 · 短视频脚本生成 Agent

AI 驱动的短视频内容创作助手，输入店铺信息即可一键生成账号资料、视频口播脚本和拍摄要点。

## 支持行业

| 餐饮 | 服装 | 二手车 | 民宿 | 通用 |
|------|------|--------|------|------|

## 功能

- **账号资料建议**：昵称、简介、头像建议、一句话定位
- **视频脚本生成**：3秒钩子 + 完整口播 + 拍摄要点 + 分镜
- **文案工坊**：支持缩短、加反差、强调下班场景等多方向改写
- **批量生成**：一次生成多期脚本，适合连续发布

## 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 在线演示

👉 [Streamlit Cloud 地址](https://creative-star-agent.streamlit.app)

## 项目文件

- `创意星脚本生成Agent.py` — 核心 Agent 引擎（行业 Playbook + 脚本生成 + 文案改写）
- `app.py` — Streamlit Web 界面
- `requirements.txt` — Python 依赖
