from abc import ABC, abstractmethod
from typing import List
from address_record import AddressRecord


class AddressParser(ABC):
    @abstractmethod
    def parse(self, file_path: str) -> List[AddressRecord]:
        pass