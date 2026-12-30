#Leaderboard Ranking (Sorting by Score) A gaming backend holds player stats as (username, score) tuples. 
# Sort the list in descending order by score to generate the top leaderboard.
 
players = [("kiran", 1450), ("divya", 2100), ("rohit", 1890)]

players.sort(key=lambda item : item[1], reverse=True) # First declare the list to be sort
                                                    # Use keys to assign lambda as a function, item as each element in each tuple 
                                                    #then use index to call the function.
                                                    #set reverse = True to set the sorting order to descenting.

print(players)
