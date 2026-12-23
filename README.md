# Shubham Tembhre - Django Portfolio

## Run it
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py seed_data          # sample content (optional)
python manage.py createsuperuser
python manage.py runserver
```
Site: http://127.0.0.1:8000/  Admin: http://127.0.0.1:8000/admin/

Upload your photo, About image and resume in Admin > Profile. Edit all other content there too.

## Chatbot with an LLM (optional)
```bash
export OPENAI_API_KEY="sk-..."      # Windows: set OPENAI_API_KEY=sk-...
export OPENAI_MODEL="gpt-4o-mini"   # optional
```
Without a key, the built-in responder answers from your database content.
