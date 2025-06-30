# Strategix9 Backend (Seed)

Toto je štartovací kód pre backend aplikácie Strategix9.
Obsahuje minimalistickú FastAPI appku, základný `requirements.txt`
a ukážkový GitHub Actions workflow, ktorý môžete neskôr rozšíriť
o reálny deploy do Databuttonu.

## Rýchly štart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Aplikácia sa spustí na `http://localhost:8000/`.

## Nasadenie

1. V Databutton-e si vytvorte projekt a prepojte ho s týmto repozitárom.
2. Nahrajte svoje `Secrets` (OPENAI_API_KEY, SUPABASE_URL, atď.).
3. Upravte sekciu **Deploy to Databutton** v `.github/workflows/ci.yml`
   tak, aby volala `databutton-cli deploy`.

---