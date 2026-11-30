import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F

args = getResolvedOptions(sys.argv, ["JOB_NAME"])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# Lecture depuis le Glue Data Catalog (zone Bronze)
ventes_df = glueContext.create_dynamic_frame.from_catalog(database="fournil", table_name="ventes_2025").toDF()
magasins_df = glueContext.create_dynamic_frame.from_catalog(database="fournil", table_name="magasins").toDF()
produits_df = glueContext.create_dynamic_frame.from_catalog(database="fournil", table_name="produits").toDF()

# Jointures, calcul du montant et extraction du mois
silver_df = (
    ventes_df
    .join(magasins_df, "id_magasin", "left")
    .join(produits_df, "id_produit", "left")
    .withColumn("montant", F.round(F.col("quantite") * F.col("prix_unitaire"), 2))
    .withColumn("mois", F.date_format(F.to_date(F.col("date_vente")), "yyyy-MM"))
)

# Écriture en Parquet partitionné par mois (zone Silver)
silver_df.write.mode("overwrite").partitionBy("mois").parquet("s3://fournil-jordan-007/silver/")

job.commit()