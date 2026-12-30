# A deployment script stores microservices as (service_name, environment, version) tuples. Produce an updated list where every service is upgraded to version "v2.0".
services = [("auth", "prod", "v1.4"), ("billing", "prod", "v1.2"), ("notify", "prod", "v1.0")]

new_services = []

for datatype, branch, version in services :
    new_version = (datatype, branch, "v2.0")
    new_services.append(new_version)
print(new_services)
    
           