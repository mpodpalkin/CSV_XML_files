import time
from typing import Dict
from address_parser import AddressParser
from csv_parser import CSVParser
from xml_parser import XMLParser
from statistics_calculator import StatisticsCalculator


class Application:
    def __init__(self):
        self.parsers: Dict[str, AddressParser] = {
            '.csv': CSVParser(),
            '.xml': XMLParser()
        }
        self.stats = StatisticsCalculator()

    def get_parser(self, file_path: str) -> AddressParser:
        for ext, parser in self.parsers.items():
            if file_path.endswith(ext):
                return parser
        raise ValueError(f"Неподдерживаемый формат файла: {file_path}")

    def process_file(self, file_path: str):
        try:
            start_time = time.time()
            parser = self.get_parser(file_path)
            records = parser.parse(file_path)
            processing_time = time.time() - start_time

            print(f"\n{'═'*50}")
            print(f"Обработка файла: {file_path}")
            print(f"Время обработки: {processing_time:.4f} секунд")
            print(f"{'═'*50}\n")

            duplicates = self.stats.find_duplicates(records)
            if duplicates:
                print("Дублирующиеся записи:")
                for record_tuple, count in duplicates.items():
                    city, street, house, floor = record_tuple
                    print(f"  {city}, {street}, {house}, {floor} этаж - {count} раз")
            else:
                print("Дублирующиеся записи не найдены")

            print()

            floor_stats = self.stats.count_floors_by_city(records)
            print("Количество зданий по этажам в каждом городе:")
            for city in sorted(floor_stats.keys()):
                floors = floor_stats[city]
                floor_str = ", ".join([f"{floor} эт.: {count}" for floor, count in sorted(floors.items())])
                print(f"  {city}: {floor_str}")

        except FileNotFoundError:
            print(f"Ошибка: файл '{file_path}' не найден")
        except Exception as e:
            print(f"Ошибка при обработке файла: {e}")

    def run(self):
        print("Программа для работы с файлами адресов")
        print("Введите путь к файлу или 'exit' для завершения\n")

        while True:
            try:
                user_input = input("Введите путь к файлу (или 'exit'): ").strip()

                if user_input.lower() == 'exit':
                    print("Завершение работы программы")
                    break

                if not user_input:
                    print("Пустой ввод. Попробуйте снова")
                    continue

                self.process_file(user_input)
                print()

            except KeyboardInterrupt:
                print("\nЗавершение работы программы")
                break
            except Exception as e:
                print(f"Неожиданная ошибка: {e}")