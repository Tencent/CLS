package main

import (
	"flag"
	"fmt"
)

func main() {
	dry := flag.Bool("dry-run", false, "print query only")
	flag.Parse()
	if *dry {
		fmt.Println("Query: * | SELECT count(*) AS total")
		fmt.Println("[dry-run] no request sent.")
		return
	}
	fmt.Println("Set APPLY=1 and fill .env to actually search; see README.")
}

