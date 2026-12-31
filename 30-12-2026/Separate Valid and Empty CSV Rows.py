#After parsing a CSV file, empty rows appear as empty tuples (). Clean the dataset by removing all empty rows

csv_rows = [(), ("id", "name"), (), ("1", "Alice"), ("2", "Bob"), ()]

empty_row = []

for i in csv_rows:
    if i != ():
        empty_row.append(i)
print(empty_row)