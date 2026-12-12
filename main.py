# Add a record to the vinyl_record_collection
def add_vinyl_record(vinyl_record_collection: list[dict],record_name: str, record_year: int, record_total_time: str, record_rpm: int, record_value: float, record_description: str, record_in_collection: bool):
    vinyl_record_collection.append({
        "name": record_name,
        "year": record_year,
        "total_runtime": record_total_time,
        "rpm": record_rpm,
        "value": record_value,
        "description": record_description,
        "is_in_collection": record_in_collection
    })

    #print list of records
    # --->loop over list
    # -------> loop again and print the record info
    # --->create a line where it seperates the the records
def print_collection(vinyl_record_collection: list[dict]) -> None:
    for record in vinyl_record_collection:
        for key in record:
            print(f"{key}: {record[key]}")
        print("========================")



def main() -> None:
    #create a list of vinyl records that are in dicts
    # ----> each dict holds name, year, total_runtime, rpm, value, description, is_in_collection
    vinyl_record_collection: list[dict] = [
        {
            "name": "Johnny Cash",
            "year": 1969,
            "total_runtime": "27:32",
            "rpm": 33,
            "value": 15,
            "description": "Original Golden Hits Volume 1",
            "is_in_collection": True
        }
    ]

    add_vinyl_record(vinyl_record_collection ,"Merle Haggard", 1968, "31:54", 33, 10.0, "And The Strangers", True)
    print_collection(vinyl_record_collection)



main()
