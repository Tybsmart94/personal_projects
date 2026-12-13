import json
import requests

file_path = "/home/ubuntu/personal_projects/Ratings Database/ReListenIndicator.csv"

with open(file_path, "r") as file:
    ratings = file.readlines()

for i in ratings:
    print(i)