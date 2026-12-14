
from Bio import SeqIO
from glob import glob

for f in glob("fasta_references/*reference.fasta"):
    records = list(SeqIO.parse(f, "fasta"))
    for record in records:
        acc = record.id.replace (".", "_")
        if "[" in record.description:
            organism = record.description.split("[")[1].split("]")[0].replace(" ","_")
            record.id = acc + "_" + organism
        else:
            record.id = acc
        record.description = ""
        SeqIO.write(records, f.replace("reference.fasta", "refs4tree.fasta"), "fasta")
        print("Done", f)
        