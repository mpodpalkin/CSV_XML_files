import csv
from typing import List
from address_parser import AddressParser
from address_record import AddressRecord


class CSVParser(AddressParser):
    def parse(self, file_path: str) -> List[AddressRecord]:
        records = []
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter=';')
            for row in reader:
                records.append(AddressRecord(
                    city=row['city'],
                    street=row['street'],
                    house=row['house'],
                    floor=int(row['floor'])
                ))
        return records