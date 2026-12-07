import create_db, etl_import

create_db.init_db()
ok, bad = etl_import.run()
print(f"✅ Загружено валидных: {ok}")
print(f"❌ Отклонено ошибочных: {bad}")
print("🏁 ГОТОВО")  
