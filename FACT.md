# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/nuclear-tests-by-year.csv')))
y=collections.Counter(); c=collections.Counter()
for x in r: y[int(x['year'])]+=int(x['tests']); c[x['country']]+=int(x['tests'])
print(sum(y.values()), y.most_common(2), c, sum(v for k, v in y.items() if k<1990)/sum(y.values()))
print([(k, v) for k, v in sorted(y.items()) if k>=1996 and v])
PY
```

Expected: 2,056 tests; 1962 178 (peak), 1958 116; US 1,030, USSR/Russia 715 (1,745 = 85%); 96.9% before 1990 ("97%"); since 1996: 1996 3 (France 1, China 2), 1998 4 (India 2, Pakistan 2), then North Korea 2006, 2009, 2013, 2016 (2), 2017. Last US test 1992, last USSR 1990. Outside: Partial Test Ban Treaty 1963.
