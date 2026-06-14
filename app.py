import streamlit as st
import pandas as pd
import os  # ファイルがあるかどうかをチェックする新しい道具

st.title("✨ 豊田自動織機・社内自己紹介サイト（デモ版） ✨")

name = st.text_input("名前を入力してください")
department = st.text_input("部署を入力してください")

submit_btn = st.button("登録する")

if submit_btn:
    if name and department:
        new_data = pd.DataFrame([[name, department]], columns=["名前", "部署"])
        
        filename = "members.csv"
        
        # もし「members.csv」がまだ存在しなかったら...
        if not os.path.exists(filename):
            # 最初の1行目（名前,部署）をつけて、Excel用(utf-8-sig)に新規作成する
            new_data.to_csv(filename, index=False, encoding="utf-8-sig")
        else:
            # すでにある場合は、2行目以降として追記する
            new_data.to_csv(filename, mode="a", header=False, index=False, encoding="utf-8-sig")
            
        st.success(f"{name}さんの情報を登録しました！")
    else:
        st.warning("名前と部署の両方を入力してください。")

# --- 【新しく追加】データの読み込み・表示エリア ---
st.write("---")  # 画面に見やすい区切り線を引く魔法
st.subheader("メンバー一覧")  # 中見出しを作る魔法

filename = "members.csv"

# もし「members.csv」というファイルが存在していたら...
if os.path.exists(filename):
    # CSVファイルを読み込んで、Python用の表データに戻す魔法
    df = pd.read_csv(filename, encoding="utf-8-sig")
    
    # 画面にExcelのような綺麗な表として表示する魔法
    st.dataframe(df)
else:
    st.write("まだ登録されたメンバーはいません。")