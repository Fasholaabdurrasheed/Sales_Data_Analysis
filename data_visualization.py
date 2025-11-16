import matplotlib.pyplot as plt


def plot_sales(df):
    df.groupby("Product Category")["Sales Amount"].sum().plot(kind= 'bar', color = 'skyblue')
    plt.title("Total Sales by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Sales Amount")
    plt.xticks(rotation = 45)
    plt.show()