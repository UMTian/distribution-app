import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def display_distribution_info(distribution_type):
    st.markdown("### ℹ️ Distribution Characteristics:")

    if distribution_type == "Normal (Gaussian)":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter           | Symbol | Description                             |
        |---------------------|--------|-----------------------------------------|
        | Mean                | μ      | shift the data eithter to right or left |
        | Standard Deviation  | σ      | Spread or width of the distribution     |
        """)

    elif distribution_type == "Log-Normal":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter           | Symbol | Description                                                                |
        |---------------------|--------|----------------------------------------------------------------------------|
        | Mean of log-values  | μ      | Controls the location (where the peak is) of the distribution on the x-axis|    |
        | Std of log-values   | σ      | Controls the spread or width (how fat the tail is)                         |
        """)

    elif distribution_type == "Uniform (Continuous)":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter     | Symbol | Description                                                                                                                                                 |
        |---------------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
        | Lower Bound   | a      | Controls the start point of the distribution on the x-axis. This is the left edge of the rectangle. Increasing 𝑎 shifts the whole distribution to the right.|
        | Upper Bound   | b      | Controls the end point of the distribution on the x-axis. This is the right edge of the rectangle. Increasing 𝑏 expands the range and flattens the height of the distribution|
        """)

    elif distribution_type == "Exponential":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter | Symbol | Description                              |
        |-----------|--------|------------------------------------------|
        | Rate      | λ      | 	Its reverse of mean . A higher 𝜆 means sharper peak. Lower 𝜆 means events are more spaced out.   |
        """)

    elif distribution_type == "Chi-Square":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter           | Symbol | Description                        |
        |---------------------|--------|------------------------------------|
        | Degrees of Freedom  | k      | Controls the skew and spread       |
        """)

    elif distribution_type == "Binomial":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter          | Symbol | Description                              |
        |--------------------|--------|------------------------------------------|
        | Number of Trials   | n      | Controls width of distribution, More n = smoother, wider shape, Low n = choppy, jagged shape. More n = distribution stretches to the right     |
        | Probability of Success | p  | Controls symmetry and skewness, If p = 0.5 → symmetric, If p < 0.5 → skewed right (tail on right), If p > 0.5 → skewed left (tail on left)     |
        """)

    elif distribution_type == "Bernoulli":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter               | Symbol | Description                             |
        |-------------------------|--------|-----------------------------------------|
        | Probability of Success  | p      | Inverse the output of other class (decrease or increase)        |
        """)

    elif distribution_type == "Poisson":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter | Symbol | Description                             |
        |-----------|--------|-----------------------------------------|
        | Lambda    | λ      |  Increasing λ shifts the whole distribution to the right, A small λ gives a small, steep, narrow hill right after the starting point, A large λ gives a long, wide hill far down the road |
        """)

    elif distribution_type == "Multinomial":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter               | Symbol | Description                                       |
        |-------------------------|--------|---------------------------------------------------|
        | Number of Trials        | n      | Controls total size — more trials → larger counts, change only scale           |
        | Probabilities of Classes| p₁, p₂, ..., pₖ | Controls how likely each outcome is. hence decreases other classes probability |
        """)

    elif distribution_type == "Discrete Uniform":

        st.markdown("**📌 Parameters:**")
        st.markdown("""
        | Parameter     | Symbol | Description                     |
        |---------------|--------|---------------------------------|
        | Lower Bound   | a      | Minimum integer value           |
        | Upper Bound   | b      | Maximum integer value           |
        """)


# Set up the page
st.set_page_config(page_title="Distribution Visualizer", layout="wide")
st.title("📊 Interactive Probability Distribution Visualizer")

# Sidebar - Choose distribution
distribution_type = st.sidebar.selectbox(
    "Select a Distribution",
    [
        "Normal (Gaussian)",
        "Log-Normal",
        "Uniform (Continuous)",
        "Exponential",
        "Chi-Square",
        "Bernoulli",
        "Binomial",
        "Multinomial",
        "Poisson",
        "Discrete Uniform"
    ]
)

# Sidebar - Common control
sample_size = st.sidebar.slider("Sample Size", 100, 10000, 1000, step=100)
bins = st.sidebar.slider("Number of Bins (for discrete only)", 5, 100, 20)

# Distribution parameters and data generator
np.random.seed(42)
data = None
x_label = "Value"
y_label = "Frequency"

if distribution_type == "Normal (Gaussian)":
    mean = st.sidebar.slider("Mean (μ)", -20.0, 20.0, 0.0)
    std = st.sidebar.slider("Standard Deviation (σ)", 0.1, 30.0, 5.0)
    data = np.random.normal(loc=mean, scale=std, size=sample_size)


elif distribution_type == "Log-Normal":
    mean = st.sidebar.slider("Mean of Underlying Normal", -5.0, 3.0, 1.0)
    sigma = st.sidebar.slider("Sigma of Underlying Normal", 0.1, 0.50, 0.5)
    data = np.random.lognormal(mean=mean, sigma=sigma, size=sample_size)

elif distribution_type == "Uniform (Continuous)":
    low = st.sidebar.slider("Lower Bound", -20.0, 20.0, 0.0)
    high = st.sidebar.slider("Upper Bound", low + 1.0, 20.0, 10.0)
    data = np.random.uniform(low=low, high=high, size=sample_size)

elif distribution_type == "Exponential":
    rate = st.sidebar.slider("Rate (λ)", 0.1, 10.0, 1.0)
    data = np.random.exponential(scale=1.0/rate, size=sample_size)

elif distribution_type == "Chi-Square":
    df = st.sidebar.slider("Degrees of Freedom (k)", 1, 20, 5)
    data = np.random.chisquare(df=df, size=sample_size)

elif distribution_type == "Binomial":
    n = st.sidebar.slider("Number of Trials (n)", 1, 20, 20)
    p = st.sidebar.slider("Probability of Success (p)", 0.0, 1.0, 0.5)
    data = np.random.binomial(n=n, p=p, size=sample_size)

elif distribution_type == "Bernoulli":
    p = st.sidebar.slider("Probability of Success (p)", 0.0, 1.0, 0.5)
    data = np.random.binomial(n=1, p=p, size=sample_size)

elif distribution_type == "Poisson":
    lam = st.sidebar.slider("Lambda (λ)", 0.1, 1.0, 1.0)
    data = np.random.poisson(lam=lam, size=sample_size)

elif distribution_type == "Multinomial":
    n = st.sidebar.slider("Number of Trials (n)", 1, 20, 20)
    p1 = st.sidebar.slider("Probability p1", 0.0, 1.0, 0.25)
    p2 = st.sidebar.slider("Probability p2", 0.0, 1.0 - p1, 0.25)
    p3 = st.sidebar.slider("Probability p3", 0.0, 1.0 - p1 - p2, 0.25)
    p4 = 1.0 - p1 - p2 - p3
    pvals = [p1, p2, p3, p4]
    data_raw = np.random.multinomial(n=n, pvals=pvals, size=sample_size)
    data = np.argmax(data_raw, axis=1)

elif distribution_type == "Discrete Uniform":
    low = st.sidebar.slider("Lower Bound", 0, 50, 0)
    high = st.sidebar.slider("Upper Bound", low + 1, 100, 10)
    data = np.random.randint(low=low, high=high+1, size=sample_size)

# Plotting
st.subheader(f"📈 {distribution_type} Distribution")
fig, ax = plt.subplots(figsize=(10, 4))

# Constant axis scale for comparison
x_min, x_max = -20, 20

if distribution_type in [
    "Normal (Gaussian)", "Log-Normal", "Uniform (Continuous)", "Exponential", "Chi-Square"]:
    sns.kdeplot(data, ax=ax, fill=True, linewidth=2)
    ax.set_xlim(x_min, x_max)
else:
    ax.hist(data, bins=bins, edgecolor='black', alpha=0.7)
    ax.set_xlim(x_min, x_max)


ax.set_xlabel(x_label)
ax.set_ylabel(y_label)
st.pyplot(fig)

# Distribution characteristics
st.markdown("### ℹ️ Distribution Characteristics:")

if distribution_type == "Normal (Gaussian)":
    st.markdown("""
    - Perfectly symmetric around the mean.
    - All measures of central tendency are equal eg:Mean = Median = Mode.
    - Defined for all real numbers eg: −∞<x<∞.
    - Its Total probability = 100%  meaning Area under curve = 1.
    - It follows Empirical Rule (68-95-99.7) ,Approx. 68% of values lie within ±1σ, 95% within ±2σ, 99.7% within ±3σ.
    - Tails never touch x-axis.
    """)

elif distribution_type == "Log-Normal":
    st.markdown("""
    - It supports values X>0 (only positive values).
    - Its Domain is defined only for positive real numbers
    - It is Skewed Bell-shaped (like normal), but not symmetric.
    - It is Right-skewed (long tail to the right).
    - Due to right-skewness its Mean > Median > Mode
    """)

elif distribution_type == "Uniform (Continuous)":

    st.markdown("""
    - All values in the range are equally likely.
    - Flat shape, has no peaks.
    - Its Skewness is 0 (if symmetrical).
    - Its Kurtosis is Lower than Normal Distribution (light tails)
    """)

elif distribution_type == "Exponential":
    st.markdown("""
    - Its shape always right-skewed (declines quickly).
    - Its mode is always at 0 (most frequent event is the immediate one).
    - Its Supports x∈[0,∞) — no negative values.
    - Its mean = standard deviation eg: μ=σ=1/λ
    - Its skeweness is 2(right-skewed)
    - Its Kurtosis is 6 (leptokurtic — fat right tail)
    """)

elif distribution_type == "Chi-Square":
    st.markdown("""
    - It is Right-skewed, but becomes more symmetric as degrees of freedom (df) increase.
    - Its supports only positive values  x∈[0,∞) — can’t be negative (squared values).
    - Its Mean μ=k, where 𝑘 is the degrees of freedom.
    - Its Varience is 𝜎=2𝑘.
    - Its Skeweness is 	√(8/𝑘) more skewed when df is small.
    - Its Kurtois is 12/k more peaked when df is small
    """)

elif distribution_type == "Binomial":
    st.markdown("""
    - Work with discrete values. Values are integers.
    - The distribution is symmetric around the mean (when p = 0.5).
    - It becomes left or right-skewed depending on p,if (when p ≠ 0.5)
    - Its Mean = np.
    - Variance = np(1-p)
    """)

elif distribution_type == "Bernoulli":
    st.markdown("""
    - Its works with Discrete data The output is either 0 or 1, nothing in between.
    - Ideal for yes/no, true/false, success/failure problems
    - It models only one random trial (unlike binomial, which models many).
    """)

elif distribution_type == "Poisson":
    st.markdown("""
    - The shape is controlled entirely by the rate of occurrence.
    - It is always Right skewed.
    - Variance = Mean = λ.
    - The occurrence of one event doesn’t affect another meaning events are independent
    """)

elif distribution_type == "Multinomial":
    st.markdown("""
    - Each trial is independent.
    - Works with discrete values.
    - Unlike Binomial which work with only 2 categories it works with multiple categories.
    """)

elif distribution_type == "Discrete Uniform":
    st.markdown("""
    - All values in the range are equally likely.
    - Flat shape, has no peaks.
    - Its Skewness is 0 (if symmetrical).
    - Its Kurtosis is Lower than Normal Distribution (light tails)
    """)

display_distribution_info(distribution_type)

st.markdown("---")
st.markdown("💡 Tip: Use the sidebar to tune parameters and observe how distribution shapes change!")

