## Mystery_Meat_Food_Poisoning_Analysis
Introduction to Bioinformatics MSc module assignment: identifying bacteria and bacterial source of a simulated food poisoning outbreak from 100 unannotated DNA sequences. 

## Summary of Findings 
Implicated food outlet = outlet 2
Other plausibly implicated food outlet: outlet two
Moderate confidence that Staphylococcus bacteria is the responsible bacteria for the food poisoning. 

## Pipeline
1. DNA sequences alignment via MUSCLE msa package in RStudio
2. PCoA and k-means clustering analyses (silhouette analysis, k = 5), in R
3. translation to protein sequences and ORF selection with Biopython
4. BLASTp: ORF validation and reference sequences & outgroup sequence selection for phylogenetic tree construction
5. rooted phylogenetic tree, in R

## limitation
further statistical tests required to increase confidence in results and to confirm if outlet 1 was also implicated. Further phylogenetic analysis is also required to determine the genus and species of bacteria.

## Files
|Filename | Purpose|
|----| —---|
| find_orfs.py | bash code for compiling dna sequences into 1 working directory|
| prepared_data.fasta | aligned DNA sequences for analysis, in fasta format|
| find_orfs.py | biopython script for ORF selection|
| all_refs.fasta | compiled reference sequences for phylogenetic tree construction|
| refs_fasta.py | biopython code for compiling reference sequences|
| phylotree_unrooted.nwk | newick unrooted phylogenetic tree(rooted in R)|
| mysterymeat_rootedtree.Rmd| rooted phylogenetic tree R code|
| Mystery_meat_phylogenetic_tree analysis.Rmd|R code for PCoA  and k-means clustering |
| *descriptions.csv |all blastp hits for cluster representative sequences|

## AI use and declarations: prompts used to find relevant literature and explain functions, before each prompt a note was made to AI source, to NOT provide code chunks
prompts:
1. what code reads fasta files in biopython language, explain how it is used
2. what literature exists that will help differentiate food poisoning associated with staph and cereus bacteria?
3. how is sed function used to rewrite fasta headers?
4.  why is rooted_NJtree function not working for my data? 
5.  give link to source explaining root issue
6.  based on marking rubric how should I structure my discussion section. don't write any discussion sections

