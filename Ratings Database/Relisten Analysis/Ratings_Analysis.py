import json

def get_dict():
    file_path = "/home/ubuntu/personal_projects/Ratings Database/Relisten Analysis/ReListenIndicator.json"

    with open(file_path, "r") as file:
        dictionary = json.load(file)

    return dictionary

def get_needed_info(dictionary):
    analysis_dict = {}

    for rating in dictionary:
        for i in rating:
            title = rating["AlbumName"]

            analysis_dict[title] = {
                "Rating":rating["AlbumScore"],
                "Indicator":rating["RelistenIndicator"]
            }

    return analysis_dict

def analysis(dictionary):
    important = "Re-listen to this ASAP"
    maybe = "Re-listen when you have time"

    results = {"High" : [], "Fun" : [], "Chance_of_Change" : []}

    for i in dictionary:
        score = dictionary[i]["Rating"]
        indicator = dictionary[i]["Indicator"]

        if score >= 9 and indicator == important:
            results["Fun"].append(i)

        elif score >= 9 and (indicator == maybe or indicator == important):
            results["Chance_of_Change"].append(i)

        elif score >= 8 and score < 9 and (indicator == maybe or indicator == important):
            results["High"].append(i)
    
    return results

def create_file(results):
    json.dump(results, open("/home/ubuntu/personal_projects/Ratings Database/Relisten Analysis/results.json", "w"), indent=4)

data = get_dict()
analysis_dict = get_needed_info(data)
results = analysis(analysis_dict)
create_file(results)