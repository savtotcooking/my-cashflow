import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="ניהול תזרים מזומנים", layout="wide")

st.title("💰 ניהול תזרים המזומנים שלי")

# יצירת בסיס נתונים זמני בזיכרון (בשלב הבא נלמד לשמור לקובץ)
if 'data' not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=['תאריך', 'סוג', 'קטגוריה', 'סכום'])

# תפריט צדדי להזנת נתונים
st.sidebar.header("הוספת תנועה חדשה")
date = st.sidebar.date_input("תאריך", datetime.date.today())
type_trans = st.sidebar.selectbox("סוג", ["הכנסה", "הוצאה"])
category = st.sidebar.selectbox("קטגוריה", ["משכורת", "אוכל", "שכר דירה", "פנאי", "אחר"])
amount = st.sidebar.number_input("סכום", min_value=0.0, step=10.0)

if st.sidebar.button("הוסף לתזרים"):
    new_row = {'תאריך': date, 'סוג': type_trans, 'קטגוריה': category, 'סכום': amount}
    st.session_state.data = pd.concat([st.session_state.data, pd.DataFrame([new_row])], ignore_index=True)
    st.sidebar.success("הנתונים נשמרו!")

# תצוגת הנתונים
col1, col2 = st.columns(2)

with col1:
    st.subheader("ריכוז נתונים")
    st.dataframe(st.session_state.data, use_container_width=True)

with col2:
    st.subheader("סיכום פיננסי")
    total_in = st.session_state.data[st.session_state.data['סוג'] == "הכנסה"]['סכום'].sum()
    total_out = st.session_state.data[st.session_state.data['סוג'] == "הוצאה"]['סכום'].sum()
    balance = total_in - total_out
    
    st.metric("סה\"כ הכנסות", f"₪{total_in:,.2f}")
    st.metric("סה\"כ הוצאות", f"₪{total_out:,.2f}")
    st.metric("יתרה", f"₪{balance:,.2f}", delta=float(balance))

# גרף פשוט
if not st.session_state.data.empty:
    st.subheader("התפלגות הוצאות")
    expenses_only = st.session_state.data[st.session_state.data['סוג'] == "הוצאה"]
    if not expenses_only.empty:
        st.bar_chart(expenses_only.set_index('קטגוריה')['סכום'])
