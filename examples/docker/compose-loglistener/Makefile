.PHONY: dry-run run clean

dry-run:
	@python3 -c 'import sys,yaml; [yaml.safe_load(open(f)) for f in sys.argv[1:]]; print("YAML OK:", " ".join(sys.argv[1:]))' docker-compose.yml

run:
	@docker compose up -d

clean:
	@docker compose down

