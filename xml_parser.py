import xml.etree.ElementTree as ET
from typing import List
from address_parser import AddressParser
from address_record import AddressRecord


class XMLParser(AddressParser):
    def parse(self, file_path: str) -> List[AddressRecord]:
        records = []
        tree = ET.parse(file_path)
        root = tree.getroot()
        for item in root.findall('item'):
            records.append(AddressRecord(
                city=item.get('city'),
                street=item.get('street'),
                house=item.get('house'),
                floor=int(item.get('floor'))
            ))
        return records