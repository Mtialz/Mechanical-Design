# ARC³ Mechanism Kinematics Lab — V2.2 Python Edition

Local research prototype. Requires Python 3.10+; no pip dependencies.

## Run on Windows / VS Code
Extract the ZIP, open the extracted directory in VS Code, and run:

```cmd
python main.py
```

Open http://127.0.0.1:8765/ if the browser does not open automatically. Keep the terminal running. Ctrl+C stops the server. Use `python main.py --port 8767` if the default port is busy. Do not open index.html directly; it requires the local server.

## Architecture
- `mechanisms/`: six independent analytical Python models exposing `domain`, `solve`, `derive`, `check`; closed-chain models also expose `pose`.
- `mechanisms/base.py`: registry, input validation, sampling and API-facing interface.
- `mechanisms/parameters.json`: Python parameter bounds and defaults (48 controls).
- `main.py`: standard-library localhost HTTP server; POST `/api/solve` and `/api/curve` accept `mechanism`, `parameters`, `input`.
- `frontend/`: original V2.1 interface split into HTML, CSS and JS; SVG geometry and responsive preview calculations remain in JavaScript. The server computes reference values and sampled curves and CSV. If connection fails, the UI labels the local preview; CSV requires Python. Keep frontend control definitions synchronized with the Python parameter schema when extending.
- `assets/`: supplied university logo.
- `tests/`: numerical and constraint tests.

Run tests from the project root: `python -m unittest discover -s tests -v`.

The six models are rack-and-pinion, revolute hinge, linear slider, slider-crank, four-bar linkage and cantilever flexure. All models are analytical, idealized reference models, not collision-checked CAD, dynamic simulations, or verified print-ready designs. No AI integration is present. The flexure assumes linear elastic small deflection; gear root geometry is approximate. The reference motion is imposed rather than contact-driven. Some dimensional parameters are metadata for out-of-plane dimensions.
