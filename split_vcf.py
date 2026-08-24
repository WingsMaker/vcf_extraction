import os

# Define the input file and chunk size
fn = "sample.vcf" # 108 GB
chunk_size = 10 * 1024 * 1024 * 1024 # 10 GB

# Check available disk space
available_space = os.statvfs("/").f_frsize * os.statvfs("/").f_bavail
print(f"Available disk space: {available_space / (1024 * 1024 * 1024)} GB")

# Split the file into chunks
chunk_number = 1
cnt = 0
chunk_filename = ""
with open(fn, "r") as file:
    while True:
        chunk = file.read(chunk_size)
        if not chunk:
            break
        cnt = 1
        if cnt == 11:
            cnt = 1
            chunk_number += 1
            if chunk_filename != "":
                chunk_file.close()

        chunk_filename = f"{fn}.part{chunk_number}"
        if cnt == 1:
            chunk_file = open(chunk_filename, "w")
            print(f"Writing chunk {chunk_number} to {chunk_filename}")
        chunk_file.write(chunk)
chunk_file.close()

print(f"File {fn} split into {chunk_number} chunks of {chunk_size / (1024 * 1024)} MB each")



