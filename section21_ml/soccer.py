import pandas as pd
import seaborn as sns
from bokeh.plotting import figure, show
from bokeh.models import HoverTool


data_frame = pd.read_csv("FIFA17_official_data.csv")
data_frame.shape
data_frame.describe()
data_frame.values
data_frame["Wage"].hist()
df1 = pd.DataFrame(data_frame, columns=["Name","Wage","Value"])

def value_to_float(x):
    if (type(x) == float or type(x) == int):
        return x
    elif ('K' in x):
        if (len(x) > 1):
            return float(x.replace("K", "")) * 1000
        return 1000
    elif ('M' in x):
        if (len(x) > 1):
            return float(x.replace("M", "")) * 1000000
        return 1000000
    elif ('B' in x):
        if (len(x) > 1):
            return float(x.replace("B", "")) * 1000000000
        return 1000000000
    return 0.0

wage = df1["Wage"].replace("[\€,]", "", regex=True).apply(value_to_float)
value = df1["Value"].replace("[\€,]", "", regex=True).apply(value_to_float)

df1["Wage"] = wage
df1["Value"] = value

df1["Difference"] = df1["Value"] - df1["Wage"]
df1.sort_values("Difference", ascending=False)

sns.set()

graph = sns.scatterplot(x="Wage", y="Value", data=df1)
graph

TOOLTIPS = HoverTool(tooltips=[
    ("index", "$index"),
    ("(Wage, Value)", "(@Wage, @Value)"),
    ("Name", "@Name")]
)

p = figure(title="Soccer", x_axis_label="Wage", y_axis_label="Value", tools=[TOOLTIPS])
p.circle("Wage", "Value", size=10, source=df1)
show(p)