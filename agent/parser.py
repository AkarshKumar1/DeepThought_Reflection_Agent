import csv

def load_tree(filepath):
    nodes = {}

    with open(filepath, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            nodes[row["id"]] = row

    return nodes