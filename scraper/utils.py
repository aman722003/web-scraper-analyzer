import csv


def save_to_csv(data, filepath):

    with open(filepath, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow(["Quote", "Author", "Tags"])

        for item in data:

            writer.writerow([
                item["quote"],
                item["author"],
                ", ".join(item["tags"])
            ])