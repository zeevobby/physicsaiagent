import streamlit as st
from agent import solve_physics
import matplotlib.pyplot as plt
import io
import base64

def generate_diagram():
    fig, ax = plt.subplots()
    ax.arrow(0, 0, 1, 0.5, head_width=0.1, head_length=0.1, fc='blue', ec='blue')
    ax.text(1.1, 0.5, 'Velocity')
    ax.set_xlim(-0.5, 2)
    ax.set_ylim(-0.5, 1)
    ax.set_title('Sample Diagram')
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()

st.title("📘 Class 11 Physics Problem Solver")
st.write("Enter your physics question below:")

problem = st.text_area("Physics Problem:")

if st.button("Solve"):
    with st.spinner("Solving..."):
        solution = solve_physics(problem)
        diagram = generate_diagram()
        st.markdown("### ✅ Step-by-step Solution:")
        st.write(solution)
        st.markdown("### 🧭 Visual Diagram:")
        st.image(f"data:image/png;base64,{diagram}")