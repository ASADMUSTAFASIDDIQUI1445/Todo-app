#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application.

This module initializes and runs the CLI application according to the
Phase I In-Memory Todo Console Application specification.
"""

from cli import CLI


def main():
    """Main function to run the Todo Console Application."""
    try:
        cli = CLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please try again or contact support if the problem persists.")


if __name__ == "__main__":
    main()