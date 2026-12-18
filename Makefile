.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1654 demo
grafico:
	./bin/ara1654 grafico assets/grafico.svg
serve:
	./bin/ara1654 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1654 grafico .check-grafico.svg
	diff assets/grafico.svg .check-grafico.svg
	rm -f .check-grafico.svg
	./bin/ara1654 demo > /dev/null
	./bin/ara1654 ferment exemplo/fermentacao.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules bin/.ara1654-bin .check-grafico.svg
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
