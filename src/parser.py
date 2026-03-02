import csv

def load_candidates(file_path):
    candidates = []
    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row['skills'] = row['skills'].split(";")
            row['cgpa'] = float(row['cgpa'])
            row['projects'] = int(row['projects'])
            candidates.append(row)
    return candidates