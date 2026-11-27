import sqlite3
import urllib.request

conn = sqlite3.connect('emaildb.sqlite')
cur = conn.cursor()

cur.execute('DROP TABLE IF EXISTS Counts')
cur.execute('CREATE TABLE Counts (org TEXT, count INTEGER)')

url = 'http://py4e-data.dr-chuck.net/mbox.txt'
print('Descargando mbox.txt...')
response = urllib.request.urlopen(url)
data = response.read().decode()

for line in data.splitlines():
    if line.startswith('From '):
        pieces = line.split()
        if len(pieces) < 2:
            continue
        email = pieces[1]
        if '@' in email:
            org = email.split('@')[1]
            cur.execute('SELECT count FROM Counts WHERE org = ?', (org,))
            row = cur.fetchone()
            if row is None:
                cur.execute('INSERT INTO Counts (org, count) VALUES (?, 1)', (org,))
            else:
                cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?', (org,))

conn.commit()
cur.close()
conn.close()

print('Base de datos emaildb.sqlite creada correctamente.')
