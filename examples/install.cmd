python -m venv .venv
call .venv\Scripts\activate
pip install build
python -m build --outdir dist ..\
pip install dist\peal_social-2.0.0a2-py3-none-any.whl --force-reinstall
