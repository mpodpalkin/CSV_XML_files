from dataclasses import dataclass
from typing import Tuple


@dataclass
class AddressRecord:
    city: str
    street: str
    house: str
    floor: int

    def to_tuple(self) -> Tuple[str, str, str, int]:
        return self.city, self.street, self.house, self.floor