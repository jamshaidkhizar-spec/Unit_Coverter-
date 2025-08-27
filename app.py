import streamlit as st

# Streamlit page settings
st.set_page_config(page_title="Unit Converter", page_icon="🔁", layout="centered")

st.title("🔁 Unit Converter")
st.write("Easily convert between common units (length, mass, temperature).")

# --- Unit definitions ---
LENGTH_UNITS = {
    "mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
    "inch": 0.0254, "ft": 0.3048, "yd": 0.9144, "mile": 1609.34,
}

MASS_UNITS = {
    "mg": 1e-6, "g": 1e-3, "kg": 1,
    "lb": 0.453592, "oz": 0.0283495,
}

# Conversion functions
def convert_length(value, from_unit, to_unit):
    return value * LENGTH_UNITS[from_unit] / LENGTH_UNITS[to_unit]

def convert_mass(value, from_unit, to_unit):
    return value * MASS_UNITS[from_unit] / MASS_UNITS[to_unit]

def convert_temperature(value, from_unit, to_unit):
    # Convert input to Celsius first
    if from_unit == "C":
        celsius = value
    elif from_unit == "K":
        celsius = value - 273.15
    elif from_unit == "F":
        celsius = (value - 32) * 5/9
    # Convert Celsius to target
    if to_unit == "C":
        return celsius
    elif to_unit == "K":
        return celsius + 273.15
    elif to_unit == "F":
        return celsius * 9/5 + 32

# --- Streamlit UI ---
category = st.selectbox("Choose category", ["Length", "Mass", "Temperature"])

if category == "Length":
    units = list(LENGTH_UNITS.keys())
    convert_func = convert_length
elif category == "Mass":
    units = list(MASS_UNITS.keys())
    convert_func = convert_mass
else:
    units = ["C", "K", "F"]
    convert_func = convert_temperature

col1, col2 = st.columns(2)
from_unit = col1.selectbox("From", units)
to_unit = col2.selectbox("To", units, index=1 if len(units) > 1 else 0)

value = st.number_input("Enter value", value=1.0)

if st.button("Convert"):
    if from_unit == to_unit:
        result = value
    else:
        result = convert_func(value, from_unit, to_unit)
    st.success(f"{value} {from_unit} = {result:.4g} {to_unit}")
