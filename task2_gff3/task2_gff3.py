manul_genes = {}

with open("annotation.gff3", "r") as manul_gff3:
    for line in manul_gff3:
        if line.startswith('#'):
            continue
        manul_gf = line.strip().split('\t')


        attributes = manul_gf[8].split(';')
        id_value = ''
        parent_values = ''
        for attribute in attributes:
            if attribute.startswith('ID='):
                id_value = attribute.split('=')[1]
            elif attribute.startswith('Parent='):
                parent_values = attribute.split('=')[1]


        feature_type = manul_gf[2]
        start = int(manul_gf[3])
        end = int(manul_gf[4])
        strand = manul_gf[6]


        if feature_type == 'gene':
            manul_genes[id_value] = {
                'start': start,
                'end': end,
                'strand': strand,
                'exons':[],
                'CDS':[]

            }
        elif feature_type == 'exon':
            manul_genes[parent_values]['exons'].append((start, end))
        elif feature_type == 'CDS':
            manul_genes[parent_values]['CDS'].append((start, end))


print('gene_id', '5_UTR', '3_UTR')

for gene_id in manul_genes:
    gene = manul_genes[gene_id]
    exons = manul_genes[gene_id]['exons']
    cds = manul_genes[gene_id]['CDS']
    exon_starts =[]
    exon_ends = []
    cds_starts = []
    cds_ends = []
    for exon in exons:
        exon_starts.append(exon[0])
        exon_ends.append(exon[1])
    first_exon_start = min(exon_starts)
    last_exon_end = max(exon_ends)
    for cds in cds:
        cds_starts.append(cds[0])
        cds_ends.append(cds[1])
    first_cds_start = min(cds_starts)
    last_cds_end = max(cds_ends)
    strand = gene['strand']
    if strand =='+':
        five_UTR = first_cds_start - first_exon_start
        three_UTR = last_exon_end - last_cds_end
    elif strand == '-':
        five_UTR = last_exon_end - last_cds_end
        three_UTR = first_cds_start - first_exon_start
    

    print(gene_id, five_UTR, three_UTR, sep='\t')