import sys
if len(sys.argv) >= 3:
    start_ln = int(sys.argv[1])
    last_ln = int(sys.argv[2])
    txt_len = int(sys.argv[3])
else:
  start_ln = 3450
  last_ln = start_ln + 20
  txt_len = 80

input_file = "sample.vcf"

with open(input_file, 'r') as text_file:
    lines = text_file.readlines()
for line in lines[start_ln:last_ln]:
    ln = line.rstrip('\n')
    print(ln[:txt_len])    
