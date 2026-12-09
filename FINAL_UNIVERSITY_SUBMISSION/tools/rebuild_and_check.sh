#!/usr/bin/env bash
# Rebuild the supervisor-revision edition (REM_Thesis_Submission_2026_FINAL_v3) from FINAL_THESIS_CONSOLIDATION and run every check.
# The earlier editions (REM_Thesis_Submission_2026, _HUMANIZED, _FINAL, _FINAL_v2) are frozen and are not rebuilt. Run from the repository root.
set -u
S=FINAL_UNIVERSITY_SUBMISSION; L=$S/validation_logs; T=$S/thesis/tools
PY='import sys; sys.modules["cryptography"]=None; import runpy; sys.argv=[sys.argv[1]]; runpy.run_path(sys.argv[0], run_name="__main__")'
python3 FINAL_UNIVERSITY_SUBMISSION/tools/per_backbone_analysis.py > $L/per_backbone_analysis.out.txt
python3 $S/tools/apply_submission_edits.py || exit 1
python3 $S/tools/apply_final_audit_and_humanization.py || exit 1
python3 $S/tools/apply_final_submission_revision.py || exit 1
python3 $S/tools/apply_editorial_standard_revision.py || exit 1
python3 $S/tools/apply_supervisor_revision_2026_12_06.py || exit 1
python3 $S/tools/make_submission_figures.py
python3 $T/make_appendix_c.py && python3 $S/tools/apply_supervisor_revision_2026_12_06.py --post-appendix && python3 $T/references.py && python3 $T/check_citations.py > $L/citation_check.txt
python3 -c "import sys; sys.modules['cryptography']=None; import runpy; sys.argv=['build_thesis.py']; runpy.run_path('$T/build_thesis.py', run_name='__main__')" > $L/build_log.txt 2>&1
cp $S/thesis/build/page_map.json $L/page_map.json
pdffonts $S/thesis/REM_Thesis_Submission_2026_FINAL_v3.pdf > $L/pdffonts.txt
for f in verify_pdf_fonts check_list_pages check_table_wrapping check_thesis_numbers_final final_numeric_trace consistency_scan term_inventory check_supervisor_revision; do
  (cd $S/tools && python3 -c "import sys; sys.modules['cryptography']=None; import runpy; sys.argv=['$f.py']; runpy.run_path('$f.py', run_name='__main__')" > ../validation_logs/$f.out.txt 2>&1; echo "$f exit=$?")
done
grep "pass 2" $L/build_log.txt
python3 $S/tools/verify_audit_claims.py > $L/verify_audit_claims.out.txt; echo "verify_audit_claims exit=$?"
