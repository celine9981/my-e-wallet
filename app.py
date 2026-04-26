import pandas as pd
import streamlit as st
from datetime import datetime


st.set_page_config(page_title="个人记账助手", page_icon="💰", layout="centered")

st.title("💰 个人记账助手")
st.write("用最简单的方式记录每一笔收支，慢慢变得更会生活呀 ✨")

if "records" not in st.session_state:
    st.session_state.records = []

amount = st.number_input("请输入金额（元）", min_value=0.0, step=1.0, format="%.2f")
category = st.selectbox("收支类型", ["餐饮", "交通", "购物", "工资", "其他"])
record_type = st.radio("本次记录属于", ["支出", "收入"], horizontal=True)
note = st.text_input("备注", placeholder="例如：今天吃了顿好的")

if st.button("记一笔", type="primary"):
    if amount <= 0:
        st.warning("请输入大于 0 的金额后再记录。")
    else:
        st.session_state.records.append(
            {
                "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "类型": record_type,
                "分类": category,
                "金额": round(amount, 2),
                "备注": note.strip(),
            }
        )
        st.success("记录成功，继续加油记账！🎉")

st.divider()
st.subheader("📒 历史账单")

if st.session_state.records:
    df = pd.DataFrame(st.session_state.records)
    st.dataframe(df, use_container_width=True, hide_index=True)

    total_expense = df.loc[df["类型"] == "支出", "金额"].sum()
    total_income = df.loc[df["类型"] == "收入", "金额"].sum()
    balance = total_income - total_expense
else:
    st.info("还没有账单，先记一笔吧～")
    total_expense = 0.0
    total_income = 0.0
    balance = 0.0

st.divider()
st.subheader("📊 当前汇总")

col1, col2, col3 = st.columns(3)
col1.metric("总支出", f"¥ {total_expense:,.2f}")
col2.metric("总收入", f"¥ {total_income:,.2f}")
col3.metric("结余", f"¥ {balance:,.2f}")
