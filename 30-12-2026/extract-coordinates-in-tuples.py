#A logistics app stores a delivery driver's route as a list of immutable (latitude, longitude) tuples. Extract and print the final destination coordinates.

# Here we can use tuple unpacking, create variable to the currensponding elements in the list on the left side and then use the tuple name on the right side.
route = [(9.9312, 76.2673), (10.0159, 76.3419), (10.5276, 76.2144)]
lat, lng = route[2]
print('lat :', lat ,"lng:", lng)
