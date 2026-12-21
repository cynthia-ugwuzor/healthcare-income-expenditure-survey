import argparse
import csv
import os
from pathlib import Path
from pymongo import MongoClient
from dotenv import load_dotenv
from models import User, CATEGORIES

load_dotenv()
FIELDS = ['age', 'gender', 'total_income', *[f'expense_{c}' for c in CATEGORIES], 'created_at']

def export_rows(collection, output):
    count = 0
    with Path(output).open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for document in collection.find({}, {'_id': 0}):
            user = User(age=int(document['age']), gender=document['gender'],
                        total_income=float(document['total_income']),
                        expenses={c: float(document['expenses'].get(c, 0)) for c in CATEGORIES},
                        created_at=document['created_at'])
            writer.writerow(user.to_row())
            count += 1
    return count

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='survey_data.csv')
    args = parser.parse_args()
    with MongoClient(os.environ['MONGO_URI'], serverSelectionTimeoutMS=4000) as client:
        count = export_rows(client[os.getenv('MONGO_DB', 'health_survey')]['participants'], args.output)
    print(f'Exported {count} records to {args.output}')
