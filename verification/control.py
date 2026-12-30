# Theorem 2.4 specialized to Q3 x Q3
def label(u):
    return (u&3) ^ (3 if u&4 else 0)
def color(x):
    i,j=label(x>>3),label(x)
    p=x.bit_count()%2
    return 4+(x>>3).bit_count()%2 if i==j else (i,j)[p]
print(*map(color,range(64)))
