# Testing Patterns

- Run project-native tests for impacted modules (framework=unknown)
- Add or adjust tests that cover modified acceptance criteria
- Run project-native tests for impacted modules (framework=none currently configured)
- Build/Test command: npm run lint
- Build/Test command: "D:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest tests/test_calculator.py tests/test_ui.py tests/test_history.py -v --tb=short -x --rootdir=. --confcutdir=. -p no:flask
- Build/Test command: "D:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest tests/test_dashboard.py tests/test_filters.py tests/test_visualization.py tests/test_predictions.py -v --tb=short -x --rootdir=. --confcutdir=. -p no:flask
- Build/Test command: npm run build
- Build/Test command: "D:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest tests/test_app.py -v --tb=short -x --rootdir=. --confcutdir=. -p no:flask
- Build/Test command: "D:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest tests/test_calculator.py tests/test_math_functions.py tests/test_history.py tests/test_memory.py -v --tb=short -x --rootdir=. --confcutdir=. -p no:flask
- Build/Test command: "D:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest tests/test_calculator.py -v --tb=short -x --rootdir=. --confcutdir=. -p no:flask
- Build/Test command: "d:\autonomous-dev-agent\.venv\Scripts\python.exe" -m pytest -q
- Build/Test command: npm install --legacy-peer-deps && npx jest --passWithNoTests
- Execute discovered test command: npm test
- Build/Test command: npm test
