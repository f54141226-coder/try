# %%
import streamlit as st
import random

# 1. 初始化餐廳資料庫 (使用 session_state 確保資料不會因為頁面重整而消失)
if 'restaurant_list' not in st.session_state:
    st.session_state.restaurant_list = ["鼎泰豐", "麥當勞", "一蘭拉麵", "巷口乾麵"]

# 頁面標題與視覺
st.title("🍴 今天吃什麼？")
st.subheader("隨機餐廳抽選助手")

# --- 第一部分：隨機抽選 ---
st.divider()
st.header("🎯 抽選餐廳")

if st.button("點我隨機選一家！", type="primary"):
    if st.session_state.restaurant_list:
        selected = random.choice(st.session_state.restaurant_list)
        st.balloons() # 噴發祝賀彩帶
        st.success(f"結果出爐！今天就去吃：**{selected}**")
    else:
        st.warning("資料庫目前是空的，請先新增餐廳。")

# --- 第二部分：新增與管理資料 ---
st.divider()
st.header("📥 新增餐廳資料")

# 新增餐廳的輸入框
new_restaurant = st.text_input("輸入餐廳名稱：", placeholder="例如：台南牛肉湯")

if st.button("新增至資料庫"):
    if new_restaurant:
        if new_restaurant not in st.session_state.restaurant_list:
            st.session_state.restaurant_list.append(new_restaurant)
            st.toast(f"已成功加入：{new_restaurant}")
        else:
            st.error("這家餐廳已經在清單中囉！")
    else:
        st.info("請輸入名稱再按新增。")

# --- 第三部分：查看當前清單 ---
with st.expander("查看目前所有的餐廳清單"):
    if st.session_state.restaurant_list:
        for i, r in enumerate(st.session_state.restaurant_list, 1):
            st.write(f"{i}. {r}")
    else:
        st.write("目前清單空空如也。")


