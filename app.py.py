import streamlit as st
import pandas as pd
import random
import requests
import seaborn as sns
import matplotlib.pyplot as plt
import urllib.parse

st.set_page_config(page_title="Aneeza Blood Bank", page_icon="🩸", layout="wide")

# ---------- FIRST PAGE ----------
st.image("https://images.unsplash.com/photo-1615461066841-6116e610de54?w=1000", caption="Ek Qatra, Ek Zindagi")
st.title("🩸 ANEEZA BLOOD BANK")
st.markdown("### Khoon ka atiya, zindagi ka tohfa! ❤️")
st.write("Toba Tek Singh aur aas paas ke ilaqe ke liye banayi gayi app. Kisi ko khoon chahiye ho to yahan se foran donor mil jayega.")

def make_whatsapp_link(phone, name, blood):
    clean = phone.replace(" ", "").replace("-", "").replace("+", "")
    if clean.startswith("0"):
        clean = "92" + clean[1:]
    msg = f"Assalam-o-Alaikum {name}! Mujhe {blood} blood ki emergency zaroorat hai. Kya aap donate kar sakte hain? Aneeza Blood Bank App se contact kar raha hun."
    encoded_msg = urllib.parse.quote(msg)
    return f"https://wa.me/{clean}?text={encoded_msg}"

# ---------- RANDOM DATA ----------
if 'donors' not in st.session_state:
    names = ["Ahmed", "Ayesha", "Bilal", "Fatima", "Usman", "Ali", "Hira", "Hamza", "Aneeza"]
    bloods = ["A+", "B+", "O+", "AB+", "A-", "O-"]
    cities = ["Toba Tek Singh", "Gojra", "Faisalabad", "Jhang", "Kamalia"]
    fake_data = []
    for i in range(15):
        fake_data.append({
            "Name": random.choice(names) + " " + str(random.randint(1, 99)),
            "Blood Group": random.choice(bloods),
            "City": random.choice(cities),
            "Age": random.randint(18, 45),
            "Phone": f"0300123456{random.randint(0,9)}"
        })
    st.session_state.donors = pd.DataFrame(fake_data)

# ---------- STATS ----------
c1, c2, c3 = st.columns(3)
c1.metric("Total Donor", len(st.session_state.donors))
c2.metric("Total Sheher", st.session_state.donors["City"].nunique())
c3.metric("O- Emergency Donor", len(st.session_state.donors[st.session_state.donors["Blood Group"] == "O-"]))
st.divider()

# ---------- EMERGENCY ----------
st.markdown("### 🚨 EMERGENCY HAI?")
if st.button("🚨 EMERGENCY - O- Donor Dhoondo (Sab ko lagta hai)", use_container_width=True, type="primary"):
    emergency = st.session_state.donors[st.session_state.donors["Blood Group"] == "O-"]
    st.error(f"Emergency! O- ke {len(emergency)} donor mile hain, inko foran call / WhatsApp karo!")
    for index, row in emergency.iterrows():
        wa_link = make_whatsapp_link(row['Phone'], row['Name'], row['Blood Group'])
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"*{row['Name']}* - {row['City']} - {row['Phone']}")
        with col2:
            st.markdown(f"[📞 CALL](tel:{row['Phone']})")
        with col3:
            st.markdown(f"[💬 WhatsApp]({wa_link})")
    if len(emergency) == 0:
        st.warning("O- ka koi donor nahi mila!")
st.divider()

# ---------- ADD DONOR ----------
st.header("➕ Naya Donor Add Karo")
col1, col2 = st.columns(2)
with col1:
    name = st.text_input("Donor ka Naam")
    blood = st.selectbox("Blood Group", ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"])
with col2:
    city = st.text_input("Sheher")
    phone = st.text_input("Mobile Number - jaise 03001234567")

if st.button("Donor Save Karo"):
    if name and city and phone:
        new_row = pd.DataFrame([{"Name": name, "Blood Group": blood, "City": city, "Age": 22, "Phone": phone}])
        st.session_state.donors = pd.concat([st.session_state.donors, new_row], ignore_index=True)
        st.success(f"Shukriya {name}! Aapka {blood} save ho gaya.")
        st.balloons()
    else:
        st.error("Naam, Sheher aur Number zaroor likho!")

# ---------- API ----------
st.header("🌐 API Se Online Donor")
if st.button("API Se Donor Lao"):
    res = requests.get("https://jsonplaceholder.typicode.com/users/1")
    if res.status_code == 200:
        data = res.json()
        st.info(f"Online Donor: {data['name']} | City: {data['address']['city']} | Phone: {data['phone']}")
    else:
        st.error