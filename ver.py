import sqlite3

conn = sqlite3.connect('emaildb.sqlite')
cur = conn.cursor()

cur.execute('SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10')
print('Top 10 organizaciones:')
for row in cur:
    print(row)

cur.execute('SELECT COUNT(*) FROM Counts')
print('Total organizaciones:', cur.fetchone()[0])

cur.execute('SELECT SUM(count) FROM Counts')
print('Total correos:', cur.fetchone()[0])

cur.close()
conn.close()
