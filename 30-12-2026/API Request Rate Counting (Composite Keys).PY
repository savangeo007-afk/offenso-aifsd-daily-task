#An analytics logger records each request as a (http_method, endpoint) tuple.
# Count how many times each endpoint was hit with each method
#EXPECTED OUTPUT: {('GET', '/home'): 3, ('POST', '/login'): 1, ('GET', '/items'): 1}


logs = [("GET", "/home"), ("POST", "/login"), ("GET", "/home"), ("GET", "/items"), ("GET", "/home")] 
count = {}
for log in logs:
    if log in count:
        count[log] += 1
    else : 
        count[log] = 1
print(count)
