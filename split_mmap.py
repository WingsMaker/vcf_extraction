# Alternative version with mmap for very large files
import mmap
import os

def split_large_file_mmap(file_path, output_file1, output_file2):
    """Splits a large file using memory mapping."""
    with open(file_path, 'rb') as f:
        # Memory map the input file
        mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        
        # Open output files with large buffers
        with open(output_file1, 'wb', buffering=8388608) as out1, \
             open(output_file2, 'wb', buffering=8388608) as out2:
            
            # Process the file line by line using memory mapping
            current_line = bytearray()
            is_first_file = True
            
            for byte in iter(lambda: mm.read(1), b''):
                if byte == b'\n':
                    current_line.extend(b'\n')
                    if is_first_file:
                        out1.write(current_line)
                    else:
                        out2.write(current_line)
                    current_line = bytearray()
                    is_first_file = not is_first_file
                else:
                    current_line.extend(byte)

        mm.close()
        
if __name__ == "__main__":
    input_file = 'out_chr1.dose.vcf'  # Replace with your large file path
    output_file1 = 'e:\\vcf\\outchrdoes-1a.txt'
    output_file2 = 'e:\\vcf\\outchrdoes-1b.txt'
    
    split_large_file_mmap(input_file, output_file1, output_file2)
