## Copiar liberias instaladas
* pip freeze > requirements.txt

## Maneras de ejecucion
* OPCIÓN 1 (RECOMENDADA): Ejecutar como módulo
    > `python -m app.main`
* OPCIÓN 2: Usar PYTHONPATH (útil en scripts / servidores)
    > `export PYTHONPATH=$(pwd)`
    > `python app/main.py`

## Logs
* Para activación o inactivación usar variable de entorno
    > `APP_ENV=dev | prod`
    > `dev` -> todos los niveles
    > `prod` -> solo critical | errores

## Test para filereader
* `PYTHONPATH=. pytest tests/ --maxfail=1 --disable-warnings -q`
* `PYTHONPATH=. pytest tests/ -q`