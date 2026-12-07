import create_db, etl_import
create_db.init_db()
print("Загружено валидных заявок:", etl_import.run()[0])
print("Отклонено ошибочных:", etl_import.run()[1])
print("ГОТОВО")
