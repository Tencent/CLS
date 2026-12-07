package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"time"
)

type logContent struct {
	Key   string `json:"key"`
	Value string `json:"value"`
}

type logEntry struct {
	Time     int64        `json:"time"`
	Contents []logContent `json:"contents"`
}

type logGroup struct {
	Logs []logEntry `json:"logs"`
}

func main() {
	dry := flag.Bool("dry-run", false, "print payload only")
	flag.Parse()

	entry := logEntry{
		Time: time.Now().Unix(),
		Contents: []logContent{
			{Key: "level", Value: "INFO"},
			{Key: "message", Value: "hello from kafka producer"},
		},
	}
	payload := logGroup{Logs: []logEntry{entry}}

	if *dry {
		b, _ := json.MarshalIndent(payload, "", "  ")
		fmt.Println(string(b))
		fmt.Println("[dry-run] no message sent; wire a Kafka client for real sends.")
		return
	}
	fmt.Println("Set APPLY=1 and configure broker to actually send; see README.")
}

