import cyvcf2

# Specify the file path
file_path = "sample-001.vcf"

# Open the VCF file
vcf = cyvcf2.VCF(file_path)

#Iterate over the variants
for variant in vcf:
    # Print the variant information
    print(variant.CHROM, variant.POS, variant.ID, variant.REF, variant.ALT, variant.INFO)

# Close the VCF file
vcf.close()
