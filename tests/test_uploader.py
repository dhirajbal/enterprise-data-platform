from ingestion.discovery import (
    get_datasets,
    get_available_dates,
    get_dataset_files,
)

from ingestion.uploader import (
    upload_file,
    upload_dataset,
    upload_dataset_by_date,
    upload_all,
)

print("=" * 80)
print("AVAILABLE DATASETS")
print("=" * 80)

print(get_datasets())


print("\n" + "=" * 80)
print("UPLOAD ONE FILE")
print("=" * 80)

dataset = "customers"

file = get_dataset_files(dataset)[0]

print(file)

# Uncomment to test
upload_file(file)


print("\n" + "=" * 80)
print("UPLOAD DATASET")
print("=" * 80)

# Uncomment to test
# print(upload_dataset("customers"))


print("\n" + "=" * 80)
print("UPLOAD SINGLE DAY")
print("=" * 80)

dates = get_available_dates("customers")

print(dates[0])

# Uncomment to test
# print(upload_dataset_by_date("customers", dates[0]))


print("\n" + "=" * 80)
print("UPLOAD EVERYTHING")
print("=" * 80)

# Uncomment to test
# print(upload_all())
