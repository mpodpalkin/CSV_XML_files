from typing import List, Dict, Tuple
from address_record import AddressRecord


class StatisticsCalculator:
    def find_duplicates(self, records: List[AddressRecord]) -> Dict[Tuple, int]:
        counter: Dict[Tuple, int] = {}
        for record in records:
            key = record.to_tuple()
            counter[key] = counter.get(key, 0) + 1
        return {k: v for k, v in counter.items() if v > 1}

    def get_unique_records(self, records: List[AddressRecord]) -> List[AddressRecord]:
        seen = set()
        unique = []
        for record in records:
            key = record.to_tuple()
            if key not in seen:
                seen.add(key)
                unique.append(record)
        return unique

    def count_floors_by_city(self, records: List[AddressRecord]) -> Dict[str, Dict[int, int]]:
        # Сначала убираем дубли
        unique_records = self.get_unique_records(records)

        # Затем считаем этажи
        city_floors: Dict[str, Dict[int, int]] = {}
        for record in unique_records:
            if 1 <= record.floor <= 5:
                if record.city not in city_floors:
                    city_floors[record.city] = {}
                if record.floor not in city_floors[record.city]:
                    city_floors[record.city][record.floor] = 0
                city_floors[record.city][record.floor] += 1

        return city_floors