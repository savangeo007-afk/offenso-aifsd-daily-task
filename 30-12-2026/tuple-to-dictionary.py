#A SQL query returns a list of (user_id, email) tuples. Convert it into a dictionary for fast O(1) lookup by user ID in your backend API.


db_rows = [(101, "anu@company.com"), (102, "rahul@company.com"), (103, "meera@company.com")] 

db_rows1 = dict(db_rows)

print(db_rows1)