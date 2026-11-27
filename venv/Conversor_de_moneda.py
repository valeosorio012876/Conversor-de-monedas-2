import streamlit as st


st.set_page_config(page_title="Conversor de monedas", page_icon="💱")
st.title("Conversor de monedas")
st.caption("Las tasas de cambio son valores fijos de ejemplo.")

with st.form("conversor"):
    moneda_origen = st.selectbox(
        "Seleccione la moneda de origen",
        ("Dólar", "Euro", "Peso Colombiano"),
    )
    monto = st.number_input(
        f"Ingrese el valor en {moneda_origen}",
        value=0.0,
        step=1.0,
        format="%.2f",
    )
    convertir = st.form_submit_button("Convertir", type="primary")

if convertir:
    if moneda_origen == "Dólar":
        resultados = (
            ("Euros", monto * 0.85),
            ("Pesos Colombianos", monto * 3800),
        )
    elif moneda_origen == "Euro":
        resultados = (
            ("Dólares", monto * 1.18),
            ("Pesos Colombianos", monto * 4500),
        )
    else:
        resultados = (
            ("Dólares", monto * 0.00026),
            ("Euros", monto * 0.00022),
        )

    st.subheader("Resultado de la conversión")
    for moneda_destino, valor in resultados:
        st.metric(label=moneda_destino, value=f"{valor:,.2f}")
