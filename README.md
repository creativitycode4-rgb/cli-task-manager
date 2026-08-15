# README.md
# CLI Task Manager
 
تطبيق سطر أوامر بسيط لإدارة المهام اليومية، مبني بـ Python.
 
## التثبيت
 
```
git clone https://github.com/YOUR-USERNAME/cli-task-manager.git
cd cli-task-manager
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
 
## الاستخدام
 
```
python -m src.task_manager add "عنوان المهمة" -p high
python -m src.task_manager list
python -m src.task_manager done 1
python -m src.task_manager search كلمة
python -m src.task_manager delete 1
```
 
## الاختبارات
 
```
pytest -v
```
