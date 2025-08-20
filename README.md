# Gera o ENV

python -m venv venv

# Instala as libs

pip install -r requirements.txt

# Roda a aplicação

uvicorn main:app --reload