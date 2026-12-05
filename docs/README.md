# Материалы к отчёту WT-11

- `otchet/wt-lab11-ostashevskaya.docx` — отчёт по лабораторной работе;
- `otchet/wt-lab11-ostashevskaya.pdf` — PDF-версия отчёта;
- `screenshots/` — скриншоты страниц, кода и терминала;
- `terminal/` — сохранённый вывод команд;
- `tools/make-report.py` — сборка отчёта DOCX;
- `tools/render_ui.py` — скриншоты страниц приложения;
- `tools/render_code.py` — рендер фрагментов кода;
- `tools/render_terminal.py` — рендер вывода команд;
- `tools/cdp_shot.py` — вспомогательный клиент headless Chrome.

## Пересборка

```bash
python3 docs/tools/render_code.py
python3 docs/tools/render_terminal.py
python3 docs/tools/render_ui.py
python3 docs/tools/make-report.py
```
