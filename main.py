class VinylRecord:
    def __init__(
        self,
        name: str,
        year: int,
        total_runtime: str,
        rpm: int,
        value: float,
        description: str,
        is_in_collection: bool

    ) -> None:
        self.name: str = name
        self.year: int = year
        self.total_runtime: str = total_runtime
        self.rpm: int = rpm
        self.value: float = value
        self.description: str = description
        self.is_in_collection: bool = is_in_collection

class VinylCollection:
    def __init__(self, records: list) -> None:
        self.records: list = []

    def print_record(self, name: str) -> None:
        for record in self.records:
            if name == record.name:
                for key, value in vars(record).items():
                    print(f"{key}: {value}")
            else:
              raise Exception("No record found with that name!")

    def add_record(self, record: VinylRecord) -> None:
        self.records.append(record)

def main() -> None:
    record: VinylRecord = VinylRecord(
        "Johnny Cash",
        1968,
        "30",
        33,
        15.68,
        "Golden Hits",
        True
    )

    collection: VinylCollection = VinylCollection(record)

    collection.add_record(record)
    collection.print_record("Johnny Cash")


main()
