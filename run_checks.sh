#!/bin/sh
# Re-runs every step and compares its standard output with the stored logs.
# Part 1: the package's own code (code/, logs/).
# Part 2: the referee's independent code (referee/code/, referee/logs/), then a
#         class-by-class comparison of the referee's classes with the package's.
# Needs Python 3.9+ and sympy (pip install sympy).  python-flint is optional:
# without it the FLINT cross-check is reported as skipped.  Timings go to work/*.err.
cd "$(dirname "$0")" || exit 2
HERE="$(pwd)"
PY="${PYTHON:-python3}"
"$PY" -c "import sympy" 2>/dev/null || { echo "sympy is required: $PY -m pip install sympy"; exit 2; }
WORK="${WORK:-$HERE/work}"
export WORK
rm -rf "$WORK"
mkdir -p "$WORK"
status=0

echo "== package code"
for step in run_chain run_typeII run_core run_nine_regular run_caseB run_g11 compare_prior run_controls; do
    printf '%-18s ' "$step"
    if ! (cd code && "$PY" -B "$step.py") > "$WORK/$step.log" 2> "$WORK/$step.err"; then
        echo "FAILED (see $WORK/$step.err)"
        status=1
        continue
    fi
    if cmp -s "$WORK/$step.log" "logs/$step.log"; then
        echo "ok   ($(tail -n 1 "$WORK/$step.err"))"
    else
        echo "OUTPUT DIFFERS from logs/$step.log"
        status=1
    fi
done

echo "== referee code (independent implementation; timings in the output are masked)"
R="$WORK/referee"
mkdir -p "$R/code" "$R/am_repo/results"
cp referee/code/*.py "$R/code/"
cp third_party/armchair-mathematics/g9_classes.json third_party/armchair-mathematics/g10_classes.json "$R/am_repo/results/"
# mask wall-clock times such as "(2.4s)" and the bare float printed by test_q.py
mask() { sed -E -e 's/[0-9]+\.[0-9]+s/T/g' -e 's/^[0-9]+\.[0-9]+(e-[0-9]+)?$/T/' "$1"; }
for step in test_q chain_mio cmp_am_mio five_mio identities_mio typeII_mio patterns_mio B4_mio \
            core_mio core_route2_mio flex_inspect flex_groebner_mio flex_control_mio flex_flint_mio caseB_mio; do
    printf '%-18s ' "$step"
    if [ "$step" = flex_flint_mio ] && ! "$PY" -c "import flint" 2>/dev/null; then
        echo "SKIPPED (python-flint not installed: $PY -m pip install python-flint)"
        continue
    fi
    args=""
    [ "$step" = flex_groebner_mio ] && args="a"
    if ! (cd "$R/code" && "$PY" -B "$step.py" $args) > "$R/$step.raw" 2> "$R/$step.err"; then
        echo "FAILED (see $R/$step.err)"
        status=1
        continue
    fi
    mask "$R/$step.raw" > "$R/$step.log"
    if cmp -s "$R/$step.log" "referee/logs/$step.log"; then
        echo "ok"
    else
        echo "OUTPUT DIFFERS from referee/logs/$step.log"
        status=1
    fi
done
printf '%-18s ' "compare_with_package"
if (cd "$R/code" && "$PY" -B "$HERE/referee/compare_with_package.py") > "$R/compare_with_package.log" 2> "$R/compare_with_package.err" \
   && cmp -s "$R/compare_with_package.log" "referee/logs/compare_with_package.log"; then
    echo "ok   (referee's classes = package's classes, C(4,3) to C(10,48) and the core lemma)"
else
    echo "FAILED (see $R/compare_with_package.log)"
    status=1
fi

if [ "$status" -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit "$status"
