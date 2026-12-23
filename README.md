# Ricardo Awards

Aplicação Django pra criar edições anuais de premiações, organizar categorias, indicar até cinco itens por categoria, adicionar menções honrosas, escolher vencedores e exibir imagens de fundo.


## Requisitos

- Python 3.10+
- pip


## Rodar localmente

```bash
apt install python3.12-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Para escolher a porta, defina `PORT` no `.env` (ex.: `PORT=9000`) ou passe na hora: `python manage.py runserver 9000`.

Abra `http://127.0.0.1:8000/` para a página pública e `http://127.0.0.1:8000/admin/` para cadastrar o conteúdo. O SQLite e o armazenamento local de imagens são usados por padrão.


## Supabase

1. Crie um projeto Supabase e copie a URL de conexão do Postgres para `DATABASE_URL`.
2. Crie um bucket público para as imagens e habilite o protocolo S3 nas configurações do Storage.
3. Copie o endpoint, a região e as credenciais S3 exibidos no Supabase para `SUPABASE_S3_ENDPOINT`, `SUPABASE_S3_REGION`, `SUPABASE_S3_ACCESS_KEY_ID` e `SUPABASE_S3_SECRET_ACCESS_KEY`; preencha também `SUPABASE_S3_BUCKET`.
4. Configure `SUPABASE_PUBLIC_MEDIA_URL` no formato `https://PROJECT_REF.supabase.co/storage/v1/object/public/BUCKET`.
5. Em produção, defina `DJANGO_DEBUG=0`, uma `DJANGO_SECRET_KEY` segura e os hosts em `DJANGO_ALLOWED_HOSTS`.

As credenciais S3 têm acesso amplo ao Storage; mantenha-as apenas no servidor e fora do repositório.


## Fazer

- função de trocar a ordem de duas categorias/indicados
- passar o controle de quais são indicados e quais são menções honrosas pra ordem, não uma coluna separada, os 5 primeiros são indicados, e os próximos 5 menções honrosas.
- player nas categorias de música e vídeo, ou links onde fizer sentido
- poder usar imagens de outros indicados pra reaproveitar
- adicionar uma descrição da categoria antes dos candidatos
