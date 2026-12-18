.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1598 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1598 demo
grafico:
	./bin/ara1598 grafico assets/grafico.svg
serve:
	./bin/ara1598 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1598 grafico /tmp/ara1598-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1598-grafico-check.svg
	./bin/ara1598 demo > /dev/null
	./bin/ara1598 triage exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
