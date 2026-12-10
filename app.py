import streamlit as st
import pandas as pd

# ---------- Page setup ----------
st.set_page_config(page_title="Sequence Generator", page_icon="🔢", layout="wide")

st.markdown("""
<style>
.hero {
    padding: 1.6rem 2rem;
    border-radius: 16px;
    background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
    color: white;
    margin-bottom: 1.2rem;
}
.hero h1 { margin: 0; font-size: 2.2rem; color: white; }
.hero p  { margin: 0.3rem 0 0 0; opacity: 0.9; }
.chip {
    display: inline-block; padding: 4px 12px; margin: 3px 4px 3px 0;
    border-radius: 999px; background: rgba(120,120,255,0.15);
    border: 1px solid rgba(120,120,255,0.35); font-weight: 600;
}
</style>
<div class="hero">
    <h1>🔢 Mathematical Sequence Generator</h1>
    <p>Explore Factorials and the Fibonacci Series interactively</p>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar controls ----------
with st.sidebar:
    st.header("⚙️ Controls")
    n = st.number_input("Enter Number / Terms (N):", min_value=1, max_value=50, value=5, step=1)
    show_steps = st.checkbox("Show factorial steps", value=True)
    chart_type = st.radio("Fibonacci chart", ["Line", "Bar"], horizontal=True)
    st.caption("N is limited to 1–50 so loops stay safe and fast.")

n = int(n)

# ---------- Calculations ----------
# Factorial uses a for loop (we know exactly how many repetitions)
fact = 1
steps = []
for i in range(1, n + 1):
    fact *= i
    steps.append(f"{i}! = {fact:,}")

# Fibonacci uses a while loop (repeat until we have n terms)
fib = [0, 1]
while len(fib) < n:
    fib.append(fib[-1] + fib[-2])
fib = fib[:n]

# ---------- Tabs ----------
tab1, tab2, tab3 = st.tabs(["📐 Factorial", "🌀 Fibonacci Series", "📘 Loop Notes"])

with tab1:
    c1, c2 = st.columns(2)
    c1.metric(f"Factorial of {n}", f"{fact:,}")
    c2.metric("Number of digits", len(str(fact)))

    st.markdown(f"**Expression:** `{n}! = " + " × ".join(str(i) for i in range(n, 0, -1)) + f" = {fact:,}`"
                if n <= 12 else f"**{n}! = {n} × {n-1} × ... × 2 × 1**")

    if show_steps:
        with st.expander("See step-by-step multiplication", expanded=False):
            for s in steps:
                st.write(s)

with tab2:
    c1, c2, c3 = st.columns(3)
    c1.metric("Terms generated", n)
    c2.metric("Last term", f"{fib[-1]:,}")
    c3.metric("Sum of terms", f"{sum(fib):,}")

    st.write(f"First {n} terms of Fibonacci series:")
    st.markdown("".join(f'<span class="chip">{x:,}</span>' for x in fib), unsafe_allow_html=True)

    df = pd.DataFrame({"Term": range(1, n + 1), "Value": fib})
    left, right = st.columns([2, 1])
    with left:
        if chart_type == "Line":
            st.line_chart(df.set_index("Term"))
        else:
            st.bar_chart(df.set_index("Term"))
    with right:
        st.dataframe(df, hide_index=True, use_container_width=True, height=300)

    if n >= 3:
        st.info(f"Ratio of last two terms: {fib[-1] / fib[-2]:.6f} (approaches the golden ratio 1.618034...)")

    st.download_button("⬇️ Download series as CSV", df.to_csv(index=False),
                       file_name=f"fibonacci_{n}_terms.csv", mime="text/csv")

with tab3:
    st.subheader("for loop vs while loop")
    st.markdown("""
- **for loop**: used when the number of repetitions is known. Factorial runs from 1 to N.
- **while loop**: used when we repeat until a condition is met. Fibonacci keeps adding until the list has N terms.
- **Input limit (1–50)**: prevents unbounded or very long loops.
    """)