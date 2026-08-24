import os

# Define the output file and chunk size
fn = "out_chr1.dose.vcf" # 108 GB
chunk_size = 10 * 1024 * 1024 * 1024 # 10 GB
chunk_number = 12

# Join the chunks back into a single file
fn = "out_chr2.dose.vcf"
with open(fn1, 'w') as output_file:
    for i in range(1, chunk_number + 1):
        chunk filename = f"{fn}.part{i}”
        print(f"reading {chunk_filename}")
        with open(chunk_filename, 'r') as chunk_file:
            while True:
                buffer = chunk_file.read(chunk_si
                if not buffer:
                    break
                output_file.write(buffer)

output_file.close()

# Remvoe the chunk files
for i in range(1, chunk_number + 1):
    os.remove(f"{fn}.part{i}")
    
print(f"Chunks joined back into a single file {fn1}")
