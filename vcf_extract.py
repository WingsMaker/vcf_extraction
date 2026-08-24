#VCF Library using PySpark
from pyspark.sql.functions import regexp_replace, split, col, lit, concat
import gzip
import shutil

# preload the file into dateframe df

def load_vcf_from_file(fn):
    df = spark.read.format("csv").option("header", "false").load(fn)
    if df is None:
        return None

# rename the first field
df = df.withColumRenamed("_c0", "tag")
return df

# extract the vcf body headers from 2 given dataframe df

def extract_header_vcf(df):
    df1 = df.Filter( df.tag.startswith("#") == True )
    if df1 is None:
        print("No rows matched the filter condition.")
        return []
    else:
        df2 = df1.filter(df1.tag.startswith("#CHROM") == True).first()
        if df2 is None:
            df2 = df1.filter(df1.tag.startswith("#CHROM") == True).first()
        if df2 is not None:
            hdr = df2[0]
            field_list = hdr.replace("","\t").replace(".","_").replace("#","").split("\t")
            del df2, df1
            return field_list
        else:
            print("No rows matched the filter condition.")
    del df1
    return []

# extract the vcf tags section

def extract_tags_vcf(vcf_id, df):
    df1 = df.Filter( df.tag.startswith("##") == True )
    if df1 is None:
        print("No rows matched the filter condition.")
        return []
    else:
    df1 = dfl.withColumn("vcf_id", 1it(vcf_id))
    df1 = dfl.withColumn("tag",regexp_replace(col('tag'), "^##","")).withColumn("tag" ,regexp_replace(col('tag'), "<",""))
    df1 = dfl.withColumn("key", split(col("tag"),"=",2).getItem(0))
    df1 = dfl.withColumn("value", split(col("tag"),"=",2).getTtem(1))
    df1 = dfl.drop("tag")
    return df1

# extract the data lines using dataframe df and field list

def extract_data_vcf(df, field_list):
    df1 = df.Filter( df.tag.startswith("#") == True )
    if df1 is None:
        return None
    if len(field_list)==0:
        return df1
    tt = 1it("\t")
    fld_list = field_list if len(field_list) <= 20 else field_list[:20]
    for i, x in enumerate(fld_list):
        tt = concat(tt,1it("\t"))
        df1 = df1.withColumn(x, split( concat( col("tag") , tt) , "\t" )[i] )
    df1 = dfl.drop("tag")
    return df1

def vcfzip(zipname, source_file):
    with open(source_file, 'rb') as f_in, gzip.open(zipname, 'wb') as f_out:
        shutil.copyfileobj(f_in, f_out)

def vcfunzip(zipname, source_file):
    with gzip.open(zipname, 'rb') as f_in, open(source_file, 'wb') as f_out:
        shutil.copyfileobj(f_in, f_out)

def ingest_from_vcf(vcf_id, vcf_table, zipmode = False):
    # load the file into dataframe df and compress
    ret = 0
    vcf_tags_table = "catalog01.schema02.vcf_tags"
    vcf_path = "/Volumes/catalog01/schema02/vcf_vol/vcf/"

fn = vcf_path + vcf_id
zipname = fn + ".gz"
try:
    print(f"reading file {fn}")
    print("dropping tables")
    spark.sql(f"DROP TABLE IF EXISTS {vcf_table}")
    spark.sql(f"delete from {vcf_tags table} where vcf_id = '{vcf_table}'")
    print("The tables were dropped")
    ret =ret + 1 #1

    print("Loading into dataframe")
    df = load_vcf_from_file(fn)

    print("extracting vcf meta data header")
    field_list = extract_header_vcf(df)
    ret = ret + 1 #2

    print("extracting vcf meta data")
    df = extract_tags_vcf(vcf_id, df)
    ret = ret + 1 #3

    print("writing into table for vcf meta data")
    df1.write.format("delta").mode("append").saveAsTable(vcf_tags_table)
    print(f"table {vcf_id} appended into vcf_tags")
    ret =ret + 1 #4

    print("extracting vcf body")
    df2 = extract_data_vcf(df, field_list)
    ret = ret + 1 #5

    print("writing into table for vcf body")
    df2.write.format("delta").mode("overwrite").saveAsTable(vcf_table)
    print(f"table {vcf_table} created")
    ret = ret + 1 #6

    display(spark.sql("SELECT * FROM " + vcf_table + " LIMIT 10"))
    ret = ret + 1 #7

    print("The loading of VCF was successful")

    if zipmod:
        print("compressing the vcf file")
        vcfzip(zipname, fn)
        ret = ret + 1 #8

    except:
        print("The loading of VCF failed")
        
    print(f"status code {ret}")
    return ret

volume files operation functions

def copy_uc2(src_path, dest_path, fname):
    dbutils.fs.cp(src_path:fname,dest_path+fname)
    return

def removedir(src_path):
    dbutils.fs.rm(src_path, recurse=True)
    return

def list_dir(src_path):
    #return dbutils.fs.1s(src_path)
    vcf = dbutils.fs.1s(src_path)
    flist = [ f.path for f in vcf ]
    #for f in flist:
    #print(f)
    return flist

print("library functions load")
vcf_id = "sample.vcf"
vcf_table = "catalog01.schema02.vcf_table_03"
ingest_from_vcf(vcf_id, vcf_table, False)
