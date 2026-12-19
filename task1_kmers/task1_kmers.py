with open("gene.fa", "r", encoding="utf-8") as manul_fasta:
    manul_f = manul_fasta.read()


manul_f_wo_top = ''
manul_f = manul_f.split('\n')
for line in manul_f:
    if not line.startswith('>'):
        manul_f_wo_top+=line
        
k = 4
freq = {}
for i in range (len(manul_f_wo_top)-k+1):
    kmer = manul_f_wo_top[i:i+k]
    if kmer in freq:
        freq[kmer] += 1
    else:
        freq[kmer] = 1


one_time_kmers = 0
several_time_kmers = 0
for key, value in  freq.items():
    if value == 1:
        one_time_kmers+=1
    else:
        several_time_kmers+=1
part_one_time_kmers = one_time_kmers/len(freq)
part_several_time_kmers = several_time_kmers/len(freq)


print(f"Доля k-меров, встречающихся ровно один раз: {part_one_time_kmers:.3f}")
print(f"Доля k-меров, встречающихся несколько раз: {part_several_time_kmers:.3f}")
print(f"Число различных k-меров: {len(freq)}")