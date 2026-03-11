import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set()

#Read the csv file
df = pd.read_csv("fedex.csv", nrows=100000)

#Print the shape, head, info, and missing values of the dataframe
# print(df.shape)
# print(df.head())
# print(df.info())
# print(df.isnull().sum())


#Drop the rows with missing values in the specified columns
df_clean = df.dropna(subset=["Actual_Shipment_Time", "Shipment_Delay", "Delivery_Status"])

#Print the shape and missing values of the cleaned dataframe
# print(df_clean.shape)
# print(df_clean.isnull().sum())


#Create a new column for the route
df_clean["Route"] = df_clean["Source"] + "-" + df_clean["Destination"]

#Print the first 5 rows of the cleaned dataframe with the new column
# print(df_clean[["Source", "Destination", "Route"]].head())


#Calculate the metrics for each route
route_metrics = (
    df_clean
    .groupby("Route")
    .agg(
        shipment_count=("Shipment_Delay", "size"),
        avg_delay_min=("Shipment_Delay", "mean"),
        delay_rate=("Delivery_Status", "mean"),
    )
    .reset_index()
)

# print(route_metrics.head())
# print(route_metrics.describe())

#Filter the routes by the shipment count
route_metrics_filtered = route_metrics[route_metrics["shipment_count"] >= 100]

#Print the worst routes by delay_rate
# print("Worst routes by delay_rate:")
# print(route_metrics_filtered.sort_values("delay_rate", ascending=False).head(10))

# print("\nBest routes by delay_rate:")
# print(route_metrics_filtered.sort_values("delay_rate").head(10))



# Worst 10 routes (highest delay_rate)
worst_routes = route_metrics_filtered.sort_values("delay_rate", ascending=False).head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x="Route", y="delay_rate", data=worst_routes)
plt.xticks(rotation=45, ha="right")
plt.ylabel("Delay Rate")
plt.title("Top 10 Most Delay-Prone Routes")
plt.tight_layout()
plt.show()

# print(worst_routes[["Route", "shipment_count", "avg_delay_min", "delay_rate"]])


# Best 10 routes (lowest delay_rate)
best_routes = route_metrics_filtered.sort_values("delay_rate").head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x="Route", y="delay_rate", data=best_routes)
plt.xticks(rotation=45, ha="right")
plt.ylabel("Delay Rate")
plt.title("Top 10 Most Reliable Routes")
plt.tight_layout()
plt.show()

# print(best_routes[["Route", "shipment_count", "avg_delay_min", "delay_rate"]])


#Plot the scatter plot of the average delay vs the delay rate
plt.figure(figsize=(8, 5))
sns.scatterplot(
    x="avg_delay_min",
    y="delay_rate",
    size="shipment_count",
    data=route_metrics_filtered
)
plt.xlabel("Average Delay (min)")
plt.ylabel("Delay Rate")
plt.title("Route Delay Rate vs Average Delay (size = volume)")
plt.tight_layout()
plt.show()