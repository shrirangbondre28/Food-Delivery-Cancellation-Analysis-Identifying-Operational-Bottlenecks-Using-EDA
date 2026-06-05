#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Core libraries
import pandas as pd
import numpy as np

# Visualization
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.max_columns', None)
sns.set_style("whitegrid")


# In[3]:


orders_df = pd.read_csv("C:\\Users\\shrir\\EDA Zomato Project\\orders_o.csv", parse_dates=["order_time", "delivery_time"])
restaurants_df = pd.read_csv("C:\\Users\\shrir\\EDA Zomato Project\\restaurants_r.csv")
partners_df = pd.read_csv("C:\\Users\\shrir\\EDA Zomato Project\\delivery_partners_dp.csv")


# In[6]:


#data preview
print(orders_df.head())

print("Orders Shape:", orders_df.shape)

print(orders_df.columns)


# In[8]:


#data types
print(orders_df.dtypes)
print("------------")

#null
print(orders_df.isnull().sum())


# In[9]:


# Unique IDs
print("Unique order_id:", orders_df["order_id"].nunique())

# Duplicate check
print("Duplicate rows:", orders_df.duplicated().sum())

# Order status distribution
print(orders_df["order_status"].value_counts())


# In[10]:


df = orders_df.merge(restaurants_df, on="restaurant_id", how="left") \
              .merge(partners_df, on="delivery_partner_id", how="left")

print(df.shape)


# In[11]:


# Delivery duration
df["delivery_duration"] = (
    df["delivery_time"] - df["order_time"]
).dt.total_seconds() / 60

# Hour
df["hour"] = df["order_time"].dt.hour

# Day of week
df["day"] = df["order_time"].dt.day_name()

# Peak hour flag
df["peak_hour"] = df["hour"].apply(lambda x: 1 if 19 <= x <= 22 else 0)


# In[12]:


# Cancellation rate
cancel_rate = (df["order_status"] == "Cancelled").mean()
print("Cancellation Rate:", cancel_rate)

# Average delivery time
print("Avg Delivery Time:", df["delivery_duration"].mean())

# Revenue overview
print("Total Revenue:", df["order_value"].sum())


# In[13]:


def cancellation_rate(group):
    return (group == "Cancelled").mean()


# In[14]:


df.groupby("hour")["order_status"].apply(cancellation_rate)


# In[15]:


#data quality 
# Invalid times
invalid = df[df["delivery_time"] < df["order_time"]]
print("Invalid rows:", len(invalid))

# Extreme durations
print(df["delivery_duration"].describe())


# In[16]:


# Check negative or extreme values
print(df["delivery_duration"].describe())

# Outliers (very high duration)
outliers = df[df["delivery_duration"] > 120]
print(len(outliers))

# Cancellation null handling
df["delivery_duration"] = df["delivery_duration"].fillna(0)


# In[17]:


# Cancellation rate
print(df["order_status"].value_counts(normalize=True))


# In[ ]:


#Univariate analysis
#understanding distributions

# Order value distribution
import matplotlib.pyplot as plt

plt.hist(df["order_value"], bins=30)
plt.title("Order Value Distribution")
plt.show()


# In[19]:


# Orders by hour
df["hour"] = df["order_time"].dt.hour

df["hour"].value_counts().sort_index().plot(kind="bar")
plt.title("Orders by Hour")
plt.show()


# In[20]:


# City distribution
df["city"].value_counts().plot(kind="bar")
plt.title("Orders by City")
plt.show()


# In[21]:


#Bivariate analysis
#Relationships

#cancellation by hour
cancel_hour = df.groupby("hour")["order_status"]\
                 .apply(lambda x: (x == "Cancelled").mean())

cancel_hour.plot(marker='o')
plt.title("Cancellation Rate by Hour")
plt.show()


# Delivery time vs cancellation
import seaborn as sns

sns.boxplot(x="order_status", y="delivery_duration", data=df)
plt.title("Delivery Duration vs Cancellation")
plt.show()


# Distance vs cancellation
sns.boxplot(x="order_status", y="distance_km", data=df)
plt.title("Distance vs Cancellation")
plt.show()


# Restaurant rating vs cancellation
sns.boxplot(x="order_status", y="rating", data=df)
plt.title("Rating vs Cancellation")
plt.show()


# Partner experience vs cancellation
sns.boxplot(x="order_status", y="experience_years", data=df)
plt.title("Experience vs Cancellation")
plt.show()



# In[22]:


#Multivariate Analysis

#Combining variables to find patterns

# Peak hour flag
df["peak_hour"] = df["hour"].apply(lambda x: 1 if 19 <= x <= 22 else 0)

# Distance bucket
df["distance_bucket"] = pd.cut(df["distance_km"],
                              bins=[0,3,7,15],
                              labels=["Short","Medium","Long"])

# Cancellation rate by multiple factors
multi = df.groupby(["peak_hour", "distance_bucket"])["order_status"] \
          .apply(lambda x: (x == "Cancelled").mean()) \
          .unstack()

print(multi)

# Heatmap
sns.heatmap(multi, annot=True, cmap="coolwarm")
plt.title("Cancellation Rate: Peak Hour vs Distance")
plt.show()


# Correlation (numerical)
corr = df[["delivery_duration", "distance_km", "rating", "experience_years"]].corr()

sns.heatmap(corr, annot=True)
plt.title("Correlation Matrix")
plt.show()


# In[25]:


#Top Drivers

# Cancellation by distance
print(df.groupby("distance_bucket")["order_status"]
      .apply(lambda x: (x == "Cancelled").mean()))
print("---------------------")

# Cancellation by rating bucket
df["rating_bucket"] = pd.cut(df["rating"],
                            bins=[0,3.5,4.5,5],
                            labels=["Low","Medium","High"])
print(df.groupby("rating_bucket")["order_status"]
      .apply(lambda x: (x == "Cancelled").mean()))


# In[26]:


#Revenue Loss
lost_revenue = df[df["order_status"] == "Cancelled"]["order_value"].sum()
print("Total Revenue Lost:", lost_revenue)


# In[27]:


#Priority Segments
priority = df.groupby(["city", "peak_hour"])["order_status"] \
    .apply(lambda x: (x == "Cancelled").mean()) \
    .sort_values(ascending=False)

print(priority.head(10))


# In[ ]:




