# import requests

# # start_time = input("enter time:")
# # end_time = input("end time:")
# # mim_magnitude = input("enter min magnitude")

# res = requests.get("https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2023-03-01&endtime=2023-03-02&minmagnitude=5")
# data = res.json()
# features = data["features"]

# for feature in features:
#     print(feature["properties"]["mag"],feature["properties"]["place"])



# import requests

# start_time = input("enter  start time:")
# end_time = input("end time:")
# min_magnitude = input("enter min magnitude:")

# res = requests.get(f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime={start_time}&endtime={end_time}&minmagnitude={min_magnitude}")
# data = res.json()
# features = data["features"]

# for feature in features:
#     print(feature["properties"]["mag"],feature["properties"]["place"])



import requests

# start_time = input("enter  start time:")
# end_time = input("end time:")
# min_magnitude = input("enter min magnitude:")

# res = requests.get(f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime={start_time}&endtime={end_time}&minmagnitude={min_magnitude}")
res = requests.get("https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2023-03-01&endtime=2023-03-02&minmagnitude=5")
data = res.json()
a=data['features']
# geometry= data["geometry"]
# print(geometry)

for geo  in a:
    print(geo['geometry'])