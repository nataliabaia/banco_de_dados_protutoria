import mysql.connector

conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    password='1416',
    database='protutoria_x'

)

cursor = conexao.cursor()

cursor.execute(
    'INSERT INTO professores_x (matricula, nome, disciplina) VALUES(555555, "Caio", "geografia")'
)

conexao.commit()

cursor.close()
conexao.close()
