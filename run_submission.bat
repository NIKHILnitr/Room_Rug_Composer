@echo off
set PYTHONIOENCODING=utf-8
set MPLBACKEND=Agg
call .\.venv\Scripts\activate
python -m rugplacer --batch --no-gui
echo.
echo Done. Outputs saved in outputs\
pause >nul


