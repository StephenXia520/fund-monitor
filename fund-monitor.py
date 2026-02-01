import streamlit as st
import requests
import pandas as pd
import time

# ########## 这里替换成你自己的基金！##########
fund_list = [
    {"name": "中欧新蓝筹灵活配置混合A", "code": "166002"},
    {"name": "中欧医疗健康混合C", "code": "003096"},
    {"name": "易方达国防军工混合C", "code": "011327"},
    # 按格式继续加：{"name": "你的基金名", "code": "基金代码"},
]
# ###########################################

# 页面适配手机，放大字体
st.set_page_config(page_title="我的基金实时估值", layout="centered")
st.title("📈 我的基金实时估值")
st.divider()

# 获取实时估值数据
def get_fund_data(code):
    try:
        url = f"https://fund.eastmoney.com/pingzhongdata/{code}.js"
        res = requests.get(url, timeout=5)
        res.encoding = "utf-8"
        content = res.text
        # 提取估值、涨跌幅
        gsz = content.split('gsz="')[1].split('"')[0]  # 实时估值
        gszzl = content.split('gszzl="')[1].split('"')[0]  # 涨跌幅(%)
        return float(gsz), float(gszzl)
    except:
        return None, None

# 实时刷新数据（手机端自动更新）
placeholder = st.empty()
while True:
    data = []
    for fund in fund_list:
        val, chg = get_fund_data(fund["code"])
        status = "📈 上涨" if chg and chg > 0 else "📉 下跌" if chg and chg < 0 else "➡️ 持平"
        chg_style = f"+{chg}%" if chg and chg > 0 else f"{chg}%" if chg else "——"
        data.append({
            "基金名称": fund["name"],
            "实时估值": val if val else "——",
            "涨跌幅": chg_style,
            "状态": status
        })
    # 生成手机适配的表格
    df = pd.DataFrame(data)
    with placeholder.container():
        st.dataframe(df, use_container_width=True, height=len(fund_list)*60+40)
        st.caption(f"数据实时更新｜最后刷新：{time.strftime('%H:%M:%S')}")
    time.sleep(30)  # 30秒自动刷新一次，可改（比如60=1分钟）
