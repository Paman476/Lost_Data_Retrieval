import os
import shutil

# STEP 1: Create folders
storage = "test_storage"
backup = "backup_data"

os.makedirs(storage, exist_ok=True)
os.makedirs(backup, exist_ok=True)

print("Folders created")

# STEP 2: Create files
with open("test_storage/file1.txt", "w") as f:
    f.write("My important document")

with open("test_storage/file2.txt", "w") as f:
    f.write("My exam assignment")

with open("test_storage/file3.txt", "w") as f:
    f.write("Confidential report")

print("Files created")

# STEP 3: Backup files (Recovery index)
for file in os.listdir(storage):
    shutil.copy(
        os.path.join(storage, file),
        os.path.join(backup, file)
    )

print("Backup created")

# STEP 4: Accidental deletion
os.remove("test_storage/file2.txt")
os.remove("test_storage/file3.txt")

print("Files deleted")

# STEP 5: Recovery process
recovered = []

for file in os.listdir(backup):
    if not os.path.exists(os.path.join(storage, file)):
        shutil.copy(
            os.path.join(backup, file),
            os.path.join(storage, file)
        )
        recovered.append(file)

print("Recovered files:", recovered)

# STEP 6: Final result
print("\nFinal files in test_storage:")
for file in os.listdir(storage):
    print(file)
