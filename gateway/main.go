package main

import (
	"log"
	"net/http"
	"os"
)

const (
	serviceName = "gateway"
	envVar      = "GATEWAY_HTTP_ADDR"
	defaultAddr = ":8080"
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
