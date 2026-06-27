import streamlit as st

st.set_page_config(
    page_title="Home Surface Area Calculator",
    page_icon="🏠",
    layout="centered",
)
st.title("🏠 Home Surface Area Calculator")

tr_ln_ft = st.number_input("Length in Feet: -", value=0, min_value=0)
tr_ln_in = st.number_input("Length in Inch: -", value=0, max_value=11, min_value=0)

tr_br_ft = st.number_input("Breadth in Feet: -", value=0, min_value=0)
tr_br_in = st.number_input("Breadth in Inch: -", value=0, max_value=11, min_value=0)

tr_ht_ft = st.number_input("Height in Feet: -", value=0, min_value=0)
tr_ht_in = st.number_input("Height in Inch: -", value=0, max_value=11, min_value=0)

L = tr_ln_ft + tr_ln_in / 12
B = tr_br_ft + tr_br_in / 12
H = tr_ht_ft + tr_ht_in / 12

rate_opt = st.segmented_control("Do you want rate or not(optional)(only for tiles)(rupees per square feet)",
                                ("With Rate", "Without Rate"))
rate = None
a = None

if rate_opt == "With Rate":
    rate = st.number_input("Rate (in square feet)", value=15, min_value=0)
    a = st.segmented_control(
        "What answer do you want?",
        [
            "Total Surface Area",
            "4 Side Walls Area",
            "4 Side Walls + Bottom Area"
        ]
    )
    if a == "Total Surface Area":
        tsa = round(2 * (L * B + B * H + L * H), 1)
        tsar = "{:.1f}".format(tsa).split(".")
        tr_tsar_1 = int(tsar[1]) / 10 * 12

        st.success(f"TSA - {tsar[0]} feet {tr_tsar_1:.0f} inch")
        st.info(f"Rate - {tsa * rate:.1f}")

    if a == "4 Side Walls Area":
        tsa = round(2 * (L + B) * H, 1)
        tr_tsa = "{:.1f}".format(tsa).split(".")
        tr_tsa_in = int(tr_tsa[1]) / 10 * 12

        st.success(f"4 Side Walls Area - {tr_tsa[0]} feet {tr_tsa_in:.0f} inch")
        st.info(f"Rate - {tsa * rate:.1f}")

    if a == "4 Side Walls + Bottom Area":
        tsa = round(2 * H * (L + B) + L * B, 1)
        tr_tsa = "{:.1f}".format(tsa).split(".")
        tr_tsa_in = int(tr_tsa[1]) / 10 * 12
        st.success(f"4 Side Walls + Bottom Area - {tr_tsa[0]} feet {tr_tsa_in:.0f} inch")
        st.info(f"Rate - {tsa * rate:.1f}")

if rate_opt == "Without Rate":
    a = st.segmented_control(
        "What answer do you want?",
        [
            "Total Surface Area",
            "4 Side Walls Area",
            "4 Side Walls + Bottom Area"
        ]
    )
    if a == "Total Surface Area":
        tsa = round(2 * (L * B + B * H + L * H), 1)
        tr_tsa = "{:.1f}".format(tsa).split(".")
        tr_tsar_1 = int(tr_tsa[1]) / 10 * 12
        st.success(f"TSA - {tr_tsa[0]} feet {tr_tsar_1:.0f} inch")

    if a == "4 Side Walls Area":
        tsa = round(2 * (L + B) * H, 1)
        tr_tsa = "{:.1f}".format(tsa).split(".")
        tr_tsar_1 = int(tr_tsa[1]) / 10 * 12
        st.success(f"4 Side Walls Area - {tr_tsa[0]} feet {tr_tsar_1:.0f} inch")

    if a == "4 Side Walls + Bottom Area":
        tsa = round(2 * H * (L + B) + L * B, 1)
        tr_tsa = "{:.1f}".format(tsa).split(".")
        tr_tsar_1 = int(tr_tsa[1]) / 10 * 12
        st.success(f"4 Side Walls + Bottom Area - {tr_tsa[0]} feet {tr_tsar_1:.0f} inch")
