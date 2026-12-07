.PHONY: dry-run run clean

dry-run:
	@test -f src/main/resources/logback.xml && echo "OK: logback.xml present" || (echo "missing logback.xml"; exit 1)

run:
	@mvn -q spring-boot:run

clean:
	@mvn -q clean

