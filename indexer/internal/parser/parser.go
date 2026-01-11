package parser

import (
	"os"
)

func OpenDump(path string) {
	f, err := os.Open(path)
	if err != nil {
		println("Error opening path")
		return
	}

}

type Page struct {
	Title string `xml:"title"`
	ID    string `xml:"id"`
}

type Paragraph struct {
	Number  int
	Page_ID string
}
