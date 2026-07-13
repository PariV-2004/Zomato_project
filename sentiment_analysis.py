import pandas as pd
df = pd.read_csv("zomato.csv",
                 encoding='latin-1',)
print(df.head())
print(df.info())
print("Shape:",df.shape)

# top 10 citites with most resturants
import matplotlib.pyplot as plt
ax = df["City"].value_counts().head(10).plot(kind="bar",color='orange',edgecolor='red',figsize=(7,5))
for container in ax.containers:
    ax.bar_label(container)
plt.title("Top 10 Cities with Most Restaurants")  
plt.xlabel("city")  
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_10_cities.png")
plt.show()

#top 10 cuisines
ax = df["Cuisines"].dropna().str.split(",").explode().value_counts().head(10).plot(kind="bar")
# explode() method is used to transform each element of a list-like to a row, replicating the index values.
for container in ax.containers:
    ax.bar_label(container)
plt.title("Top 10  most popular Cuisines")
plt.xlabel("Cuisine")    
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_10_cuisines.png")
plt.show()

# rating distribution
plt.figure(figsize=(7,5))
ax = df["Aggregate rating"].value_counts().sort_index().plot(kind="bar")
for container in ax.containers:
    ax.bar_label(container)
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.show()

# online delivery
ax = df["Has Online delivery"].value_counts().plot(kind="bar")
for container in ax.containers:
    ax.bar_label(container)
plt.title("Resturant offering online delivery")
plt.xlabel("online delivery")
plt.ylabel("number of resturants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("online_delivery.png")
plt.show()    

# 10 most reviewed restaurants
ax = df.sort_values(by="Votes", ascending=False).head(10).plot(x="Restaurant Name", y="Votes", kind="bar",figsize=(12,5))
for container in ax.containers:
    ax.bar_label(container)
plt.title("Top 10 Most Reviewed Restaurants")
plt.xlabel("Restaurant Name")
plt.ylabel("Number of Votes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_10_most_reviewed_restaurants.png")
plt.show()

# average cost for two vs aggregate rating
ax = df.groupby("Price range")["Aggregate rating"].mean().plot(kind='bar',figsize=(7,5))
for container in ax.containers:
    ax.bar_label(container, fmt="%2f")# fmt declairs format of the label, in this case 2 decimal places
plt.title("Average Rating by Price Range")
plt.xlabel('Price Range')
plt.ylabel('Average Rating')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('Average cost for two vs aggregate rating.png')
plt.show()

# table booking
ax = df['Has Table booking'].value_counts().plot(kind='bar', figsize=(7,5))
for container in ax.containers:
    ax.bar_label(container)
plt.title("Restaurants Offering Table Booking")
plt.xlabel("Table Booking")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("table_booking.png")
plt.show()

# average rating by online delivery
ax = df.groupby('Has Online delivery')['Aggregate rating'].mean().plot(kind='bar',figsize=(7,5))
for container in ax.containers:
    ax.bar_label(container, fmt="%2f")
plt.title("Average Rating by Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")    
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("average_rating_by_online_delivery.png")
plt.show()