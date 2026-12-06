import pandas as pd

# 1. Load the file.
df = pd.read_csv("bookshop_sales.csv")

# 1. What's the shape? 40 rows by 7 columns
print(df.shape)

"""
Failed attempt at 1. How many ratings are missing?
count_missing_ratings = []
for i in df["rating"].isna():
    count_missing_ratings.append(i)

print(len(missing_ratings))
"""

# 1. How many ratings are missing? 7
count_missing_ratings = 0
for i in df:
    count_missing_ratings += 1 if pd.isna("rating") else count_missing_ratings == count_missing_ratings

print(count_missing_ratings)

# 2. Add a revenue column (price × copies sold).
df["revenue"] = df["price"] * df["copies_sold"]

# 2. What's total revenue? $5,035.73
print(f" Total revenue: ${df["revenue"].sum()}")

# 3. What's revenue by genre, highest first?
print(df["revenue"].groupby(df["genre"])) # Output: <pandas.core.groupby.generic.SeriesGroupBy object at 0x79b482885940>

# 4. Which branch earned the most? Columbus (found only after running the 2 lines under "4. Confirm")
print(df["revenue"].groupby(df["branch"])) # Output: <pandas.core.groupby.generic.SeriesGroupBy object at 0x731f37582fd0>

# 4. Confirm
branches_sorted = list(df["revenue"].groupby(df["branch"]))
print(branches_sorted[0])

# 5. What's the average rating per genre?
print(df["rating"].groupby(df["genre"]).describe) # Output: <bound method SeriesGroupBy.describe of <pandas.core.groupby.generic.SeriesGroupBy object at 0x7eec8f724180>>

"""
Summary:
There are 7 books with missing ratings.
Total revenue across all 3 branches is $5,035.73
I was unable to find revenue by genre, but I did discover that the Columbus branch earned the most.
I could not list average rating per genre.
"""