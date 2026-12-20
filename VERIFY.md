# Verification

## Build

Run the following script from the repository root with a POSIX shell. The
reference builds used pdfLaTeX (TeX Live 2026), Tectonic 0.17.0 and
Poppler's `pdfinfo`. Tectonic needs a populated cache for
`--only-cached`. Omit that option on the first build if the cache is
empty.

```sh
set -eu
export SOURCE_DATE_EPOCH=1797724800
mkdir -p pdftex tectonic-out
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=pdftex paper.tex > pdftex/pass1.txt
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=pdftex paper.tex > pdftex/pass2.txt
pdflatex -halt-on-error -interaction=nonstopmode -output-directory=pdftex paper.tex > pdftex/pass3.txt
tectonic -X compile --only-cached --keep-logs --outdir tectonic-out paper.tex > tectonic-out/build.txt 2>&1
for d in pdftex tectonic-out
do
    info=$(LC_ALL=C pdfinfo "$d/paper.pdf")
    pages=$(printf '%s\n' "$info" | awk '/^Pages:/ {print $2}')
    printf '%s pages\n' "$pages"
    [ "$pages" = 9 ] || exit 1
    if grep -Ei 'undefined (references|citations)|(Reference|Citation).*undefined|Label.*may have changed|Overfull|Missing character|LaTeX Error' "$d/paper.log"
    then
        exit 1
    else
        [ "$?" -eq 1 ] || exit 1
    fi
done
```

Expected standard output

```text
9 pages
9 pages
```

## Computation

Run the following commands from the repository root with Python 3.8 or
later. The script uses only the standard library and writes its table to
standard output.

```sh
python3 blocks.py > blocks.txt || exit 1
head -n 5 blocks.txt
tail -n 1 blocks.txt
```

Expected output

```text
k b a p
0 1 1 2
1 - - -
2 1 2 5
3 2 3 13
39 1 741470 549777760901
```

For $k=0,\ldots,39$, let $L=2^k$ and $U=\min(2^{k+1},10^{12})$. The row
gives the least $b\ge1$ for which some integer $a\ge b$ makes $p=a^2+b^2$
prime in $(L,U]$. Ties go to the least $a$. Since $2b^2\le U$, the search
need only consider $b\le\lfloor\sqrt{U/2}\rfloor$. For each $b$ in
increasing order it tries $a\ge b$ in increasing order subject to
$L-b^2<a^2\le U-b^2$. Integer square roots make both endpoints exact. The
script handles even numbers separately and tries odd divisors through
$\lfloor\sqrt p\rfloor$. Three dashes mean no such prime exists.

## Reproduction

### Check the complete output

Compare the SHA-256 digest of `blocks.txt` (LF endings) and the counts
below. Use `sha256sum` from GNU Coreutils or `shasum -a 256 blocks.txt`
where available. The last command lists all rows whose minimum differs
from 1, including missing minima.

```sh
sha256sum blocks.txt
awk 'NR>1 {n[$2]++} END {print NR-1, n["-"], n[1], n[2]}' blocks.txt
awk 'NR>1 && $2!=1' blocks.txt
```

Expected output

```text
dee68cd40726602faed1b2c4400eda7a73ad55a652160b3ba77f9c98a5cfafe5  blocks.txt
40 1 38 1
1 - - -
3 2 3 13
```

The four counts are 40 blocks, one with no qualifying prime, 38 with
minimum $b=1$ and one with minimum $b=2$. The only prime in $(2,4]$ is 3,
which is not a sum of two squares. In $(8,16]$ the minimum is 2, attained
at $13=3^2+2^2$. The last block is truncated at $10^{12}$ and contains
$741470^2+1=549777760901$. The search gives no threshold for Theorem B.
