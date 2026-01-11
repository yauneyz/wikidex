BIN_DIR := bin
BINARY  := indexer

.PHONY: all build test clean

all: build

build:
	mkdir -p $(BIN_DIR)
	go build -o $(BIN_DIR)/$(BINARY) ./cmd/$(BINARY)

run:
	go run ./cmd/$(BINARY)

test:
	go test ./...


clean:
	rm -rf $(BIN_DIR)
