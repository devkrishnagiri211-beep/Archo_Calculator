# import streamlit as st
# # page config
# st.set_page_config(page_title="Archo Calculator",page_icon="🧮",layout="centered")
import math
import streamlit as st
# page config
st.set_page_config(page_title="Archo Calculator",page_icon="🧮",layout="centered")

larc = st.text_input("enter the length of arc in mm :")
r = st.text_input("enter the radius in mm :")
theta = st.text_input("enter the angle in radians :")
chord = st.text_input("enter the length of chord in mm :")

try:
    # '''larc,r given'''
    larc = float(larc)
    r = float(r)
    theta = larc / r
    st.write("the angle in radians is : ", theta)
    chord = 2 * r * math.sin(theta / 2)
    st.write("the length of chord is : ", chord)
    st.stop()
except Exception:
    pass

try:
    # '''larc,theta given'''
    larc = float(larc)
    theta = float(theta)
    r = larc / theta
    st.write("the radius is : ", r)
    chord = 2 * (larc / theta) * math.sin(theta / 2)
    st.write("the length of chord is : ", chord)
    st.stop()
except Exception:
    pass

try:
    # '''larc,chord given'''
    larc = float(larc)
    chord = float(chord)
    def find_theta(larc, chord, tol=1e-12):
        target = chord / larc
        low, high = 0.0, 2 * math.pi  # theta is between 0 and 2*pi radians
        for _ in range(100):
            mid = (low + high) / 2
            # sin(theta/2) / (theta/2) decreases as theta increases from 0 to 2*pi
            val = math.sin(mid / 2) / (mid / 2)
            if abs(val - target) < tol:
                return mid
            elif val > target:
                low = mid
            else:
                high = mid
        return (low + high) / 2

    theta = find_theta(larc, chord)
    st.write("the angle in radians is : ", theta)
    r = larc / theta
    st.write("the radius is : ", r)
    st.stop()
except Exception:
    pass

try:
    # '''r,theta given'''
    r = float(r)
    theta = float(theta)
    larc = r * theta
    st.write("the length of arc is : ", larc)
    chord = 2 * r * math.sin(theta / 2)
    st.write("the length of chord is : ", chord)
    st.stop()
except Exception:
    pass

try:
    # '''r,chord given'''
    r = float(r)
    chord = float(chord)
    theta = 2 * math.asin(chord / (2 * r))
    st.write("the angle in radians is : ", theta)
    larc = r * 2 * math.asin(chord / (2 * r))
    st.write("the length of arc is : ", larc)
    st.stop()
except Exception:
    pass

try:
    # '''theta,chord given'''
    theta = float(theta)
    chord = float(chord)
    r = chord / (2 * math.sin(theta / 2))
    st.write("the radius is : ", r)
    larc = theta * r
    st.write("the length of arc is : ", larc)
    st.stop()
except Exception:
    pass