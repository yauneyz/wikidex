package main

import (
	"log"
	"net/http"
	"os"

	"github.com/yauneyz/wikidex/indexer/internal/parser"
)

const (
	serviceName = "indexer"
	envVar      = "INDEXER_GRPC_ADDR" // reused as HTTP for now
	defaultAddr = ":50051"
)

func main() {
	parser.OpenDump()
}

func test_rpc() {
	addr := os.Getenv(envVar)
	if addr == "" {
		addr = defaultAddr
	}

	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/plain")
		_, _ = w.Write([]byte("Hello from " + serviceName + "\n"))
	})

	log.Printf("%s listening on %s", serviceName, addr)
	if err := http.ListenAndServe(addr, nil); err != nil {
		log.Fatalf("%s server error: %v", serviceName, err)
	}
}
