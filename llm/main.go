package main

import (
	"log"
	"net/http"
	"os"
)

const (
	serviceName = "llm"
	envVar      = "LLM_GRPC_ADDR"
	defaultAddr = ":50052"
)

func main() {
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
