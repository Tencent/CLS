package main

import (
	"flag"
	"fmt"
	"time"
)

func main() {
	dry := flag.Bool("dry-run", false, "print request shape only")
	flag.Parse()

	req := map[string]any{
		"TopicId": "<TopicId>",
		"LogGroupList": []any{
			map[string]any{
				"Logs": []any{
					map[string]any{
						"Time": time.Now().Unix(),
						"Contents": []any{
							map[string]string{"Key": "level", "Value": "INFO"},
						},
					},
				},
			},
		},
	}
	if *dry {
		fmt.Printf("%#v\n", req)
		fmt.Println("[dry-run] no request sent; wire tencentcloud-sdk-go for real sends.")
		return
	}
	fmt.Println("Set APPLY=1 and fill .env to actually send; see README.")
}

