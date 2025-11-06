# Python Logging Tutorial

A comprehensive collection of Python logging examples demonstrating various logging concepts and best practices.

If these scripts were useful to you, consider donating to support the Developer Service Blog: https://buy.stripe.com/bIYdTrggi5lZamkdQW

## Overview

This repository contains progressive examples that teach you how to use Python's `logging` module effectively. Each example builds upon previous concepts, from basic logging to advanced configuration.

## Project Structure

```
.
├── example01.py          # Basic logging setup
├── example02.py          # Custom formatting
├── example03.py          # File logging
├── example04.py          # Module-level logging
├── example05.py          # Custom loggers and handlers
├── example06.py
├── example07.py
├── example08.py
├── example09.py
├── example10.py          # Custom filters
├── example11.py
├── example12.py
├── example13.py          # YAML configuration
├── logging.ini           # INI configuration file
├── logging.yaml          # YAML configuration file
├── my_app/               # Example application module
│   ├── __init__.py
│   ├── main.py
│   └── database.py
└── app.log               # Generated log files
```

## Configuration Files

### logging.yaml

YAML-based logging configuration with multiple handlers (console and file) and formatters.

### logging.ini

INI-based logging configuration (alternative to YAML).

## Example Application

The `my_app` directory contains a sample application demonstrating logging in a multi-module project:

- `main.py`: Main application entry point
- `database.py`: Database module with logging

Run the example application:

```bash
python -m my_app.main
```

## Requirements

- Python 3.6+

## Log Files

Running examples that write to files will generate `app.log` files in the project directory. These files demonstrate the output format of file-based logging.

## Learning Path

1. Start with `example01.py` to understand basic logging
2. Progress through examples sequentially to learn new concepts
3. Review `logging.yaml` and `logging.ini` for configuration examples
4. Explore the `my_app` module to see logging in a real-world context

## Logging Levels

Python's logging module uses the following levels (from lowest to highest severity):

- **DEBUG**: Detailed information for diagnosing problems
- **INFO**: Confirmation that things are working as expected
- **WARNING**: Indication that something unexpected happened
- **ERROR**: A serious problem occurred
- **CRITICAL**: A serious error occurred that may cause the program to stop

## Best Practices

1. Use module-level loggers: `logger = logging.getLogger(__name__)`
2. Configure logging at the application entry point
3. Use appropriate log levels for different situations
4. Include contextual information in log messages
5. Use configuration files for production applications
6. Separate handlers for different log levels or outputs

## License

This project is intended for educational purposes.
