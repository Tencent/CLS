.PHONY: dry-run run clean

dry-run:
	@python3 -c 'import sys,yaml; [yaml.safe_load(open(f)) for f in sys.argv[1:]]; print("YAML OK:", " ".join(sys.argv[1:]))' daemonset.yaml configmap.yaml

run:
	@kubectl apply -f daemonset.yaml -f configmap.yaml

clean:
	@kubectl delete -f daemonset.yaml -f configmap.yaml --ignore-not-found

