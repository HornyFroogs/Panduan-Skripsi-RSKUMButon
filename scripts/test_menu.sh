#!/usr/bin/env bash
# Uji status kelompok dan perlindungan PDF lama tanpa instalasi TeX.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cd "$temp"
cp "$root/menu.sh" .
mkdir -p bin 01-formulir 02-proposal 03-seminar-hasil 04-skripsi 05-jurnal \
  00-contoh/{proposal,seminar-hasil,skripsi,jurnal,output} 00-output

export PATH="$PWD/bin:$PATH"
cat > bin/latexmk <<'STUB'
#!/usr/bin/env bash
tex="${!#}"
pdf="${tex%.tex}.pdf"
if [ "$pdf" = proposal.pdf ] && [ "${FAIL:-0}" = 1 ]; then
  echo '! Gagal saat mengompilasi proposal'
  exit 1
fi
echo baru > "$pdf"
STUB
for tool in xelatex biber; do
  printf '#!/bin/sh\nexit 0\n' > "bin/$tool"
done
chmod +x bin/*

for group in semua contoh; do
  if [ "$group" = semua ]; then
    src=02-proposal
    out=00-output
  else
    src=00-contoh/proposal
    out=00-contoh/output
  fi
  echo sumber-lama > "$src/proposal.pdf"
  echo tersimpan > "$out/proposal.pdf"
  status=0
  FAIL=1 ./menu.sh pdf "$group" > run.log || status=$?
  test "$status" = 1
  grep -q 'Gagal saat mengompilasi proposal' run.log
  grep -qx tersimpan "$out/proposal.pdf"
  grep -qx baru "$out/jurnal.pdf"
  ./menu.sh pdf "$group" > run.log
  grep -qx baru "$out/proposal.pdf"
done

# Simulasikan kegagalan penyalinan meskipun kompilasi berhasil.
printf '#!/bin/sh\nexit 1\n' > bin/cp
chmod +x bin/cp
echo tersimpan > 00-output/skripsi.pdf
if ./menu.sh pdf skripsi > run.log; then exit 1; fi
grep -qx tersimpan 00-output/skripsi.pdf
echo "Tes menu lulus."
