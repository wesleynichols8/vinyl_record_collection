def main() -> none:
    #create a list of vinyl records that are in dicts
    # ----> each dict holds name, year, total_runtime, rpm, value, description, is_in_collection
    vinyl_record_collection: list[dict] = [
        {
            "name": "Johnny Cash",
            "year": 1969,
            "total_runtime": "27:32",
            "rpm": 33,
            "value": 15,
            "decription": "Original Golden Hits Volume 1",
            "is_in_collection": True
        }
    ]

    print(vinyl_record_collection[0]["name"])


main()
