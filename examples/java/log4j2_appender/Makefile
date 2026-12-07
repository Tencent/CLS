.PHONY: dry-run run clean

dry-run:
	@test -f src/main/resources/log4j2.xml && echo "OK: log4j2.xml present" || (echo "missing log4j2.xml"; exit 1)

run:
	@mvn -q compile exec:java

clean:
	@mvn -q clean

