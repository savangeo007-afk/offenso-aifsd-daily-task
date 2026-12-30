#Given a list of (status_code, message) tuples from an API health check, unpack and print each response in a clean log format.  
#SAMPLE INPUT: checks = [(200, "OK"), (404, "Not Found"), (500, "Server Error")]
#expected  output = [200] OK [404] Not Found [500] Server Error

checks = [(200, "OK"), (404, "Not found"), (500, "Server Error")]

for status_code, message in checks:
    
   print([status_code], message)

