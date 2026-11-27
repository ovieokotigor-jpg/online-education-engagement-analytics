from pathlib import Path
import sqlite3,re,json,subprocess,sys
import pandas as pd
ROOT=Path(__file__).resolve().parent
def main():
 if not (ROOT/'data/raw/enrollments.csv').exists():
  from generate_data import generate
  generate()
 c=sqlite3.connect(ROOT/'education.sqlite')
 for f in (ROOT/'data/raw').glob('*.csv'):pd.read_csv(f).to_sql('raw_'+f.stem,c,if_exists='replace',index=False)
 c.executescript((ROOT/'sql/01_clean.sql').read_text())
 checks={
 'invalid_activity':"SELECT COUNT(*) FROM weekly_activity a JOIN enrollments e USING(enrollment_id) WHERE sessions<0 OR minutes<0 OR lessons_completed<0 OR week_number NOT BETWEEN 1 AND 8 OR week_end<>date(e.enrolled_at,'+'||(7*week_number-1)||' days') OR week_end>'2025-12-31'",
 'lesson_bounds':'SELECT COUNT(*) FROM enrollment_mart WHERE lessons_completed>total_lessons OR lessons_completed<0',
 'invalid_refund':"SELECT COUNT(*) FROM refunds r JOIN enrollments e USING(enrollment_id) WHERE refund_ngn<>paid_ngn OR refund_date<=enrolled_at OR refund_date>date(enrolled_at,'+14 days') OR refund_date>'2025-12-31'",
 'maturity':'SELECT COUNT(*) FROM enrollment_mart WHERE (mature_8w=1 AND observed_weeks<>8) OR (mature_8w=0 AND completed_8w IS NOT NULL)',
 'balance':'SELECT COUNT(*) FROM enrollment_mart WHERE ABS(paid_ngn-refund_ngn-net_collections_ngn)>.01 OR net_collections_ngn<0',
 'dates':"SELECT COUNT(*) FROM enrollments WHERE date(enrolled_at) IS NULL OR enrolled_at NOT BETWEEN '2024-01-01' AND '2025-12-31'"}
 results={n:c.execute(q).fetchone()[0] for n,q in checks.items()};assert not any(results.values()),results
 tables=['learners','courses','enrollments','weekly_activity','refunds','enrollment_mart','quarantine_enrollments','quarantine_activity','quarantine_refunds']
 counts={n:c.execute('SELECT COUNT(*) FROM '+n).fetchone()[0] for n in tables}
 assert counts['enrollments']==counts['enrollment_mart']==7960
 assert counts['quarantine_enrollments']==40
 for n in ['weekly_activity','refunds']:assert c.execute('SELECT COUNT(*) FROM raw_'+n).fetchone()[0]==counts[n]+counts['quarantine_'+('activity' if n=='weekly_activity' else n)]
 assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 for n in tables:pd.read_sql('SELECT * FROM '+n,c).to_csv(ROOT/'data/clean'/f'{n}.csv',index=False)
 parts=re.split(r'-- name: (\w+)\n',(ROOT/'sql/02_analysis.sql').read_text())
 for n,q in zip(parts[1::2],parts[2::2]):pd.read_sql(q,c).to_csv(ROOT/'reports'/f'{n}.csv',index=False)
 (ROOT/'sql/03_validation.sql').write_text('\n\n'.join('-- '+n+' (expect zero)\n'+q+';' for n,q in checks.items()))
 (ROOT/'reports/validation.json').write_text(json.dumps({'counts':counts,'failed_checks':results,'raw_duplicates_removed':80},indent=2));c.close()
 subprocess.run([sys.executable,str(ROOT/'analysis/eda.py')],check=True)
if __name__=='__main__':main()
