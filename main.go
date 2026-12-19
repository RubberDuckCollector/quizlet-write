package main

import (
	"context"
	"fmt"
	"github.com/urfave/cli/v3"
	"log"
	"os"
)

func main() {
	cmd := &cli.Command{
		Name:  "quizlet_write",
		Usage: "Learn vocabulary",
		Arguments: []cli.Argument{
			&cli.StringArg{
				Name: "flashcard_filepath",
			},
		},
		Action: func(context.Context, *cli.Command) error {
			// quiz()
			fmt.Println("placeholder text")
			return nil
		},
	}

	if err := cmd.Run(context.Background(), os.Args); err != nil {
		log.Fatal(err)
	}
}

func clearScreen() {
	// Source - https://stackoverflow.com/a/22892171
	// Posted by Kavu, modified by community. See post 'Timeline' for change history
	// Retrieved 2026-11-09, License - CC BY-SA 4.0
	fmt.Print("\033[H\033[2J")
}
