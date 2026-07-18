import duckdb as duck

#conectamos a nuestra base de datos local (si existe)
con = duck.connect('momentum_data.db')

#instalamos y cargamos la extencion especial (para leer mapas)
con.execute("INSTALL spatial")
con.execute("LOAD spatial")

