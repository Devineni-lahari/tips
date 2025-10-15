# %% [markdown]
# #### Data Visualization With Seaborn
# Seaborn is a Python visualization library based on Matplotlib that provides a high-level interface for drawing attractive and informative statistical graphics. Seaborn helps in creating complex visualizations with just a few lines of code. In this lesson, we will cover the basics of Seaborn, including creating various types of plots and customizing them. 

# %%
!pip install seaborn

# %%
import seaborn as sns

# %%
### Basic Plotting With Seaborn
tips=sns.load_dataset('tips')
tips

# %%
##create a scatter plot
import matplotlib.pyplot as plt

sns.scatterplot(x='total_bill',y='tip',data=tips)
plt.title("Scatter Plot of Total Bill vs Tip")
plt.show()

# %%
## Line Plot

sns.lineplot(x='size',y='total_bill',data=tips)
plt.title("Line Plot of Total bill by size")
plt.show()

# %%
## Categorical Plots
## BAr Plot
sns.barplot(x='day',y='total_bill',data=tips)
plt.title('Bar Plot of Total Bill By Day')
plt.show()

# %%
## Box Plot
sns.boxplot(x="day",y='total_bill',data=tips)

# %%
## Violin Plot

sns.violinplot(x='day',y='total_bill',data=tips)

# %%
### Histograms
sns.histplot(tips['total_bill'],bins=10,kde=True)

# %%
## KDE Plot
sns.kdeplot(tips['total_bill'],fill=True)

# %%
# Pairplot
sns.pairplot(tips)

# %%
tips

# %%
## HEatmap
corr=tips[['total_bill','tip','size']].corr()
corr

# %%
sns.heatmap(corr,annot=True,cmap='coolwarm')


# %%
import pandas as pd
sales_df=pd.read_csv('sales_data.csv')
sales_df.head()

# %%
## Plot total sales by product
plt.figure(figsize=(10,6))
sns.barplot(x='Product Category',y="Total Revenue",data=sales_df,estimator=sum)
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.show()

# %%
## Plot total sales by Region
plt.figure(figsize=(10,6))
sns.barplot(x='Region',y="Total Revenue",data=sales_df,estimator=sum)
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.show()

# %%



