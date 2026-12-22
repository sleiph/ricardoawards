#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    from dotenv import load_dotenv

    # `runserver` sem endereço usa a porta de PORT (ambiente ou .env).
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
    port = os.environ.get("PORT")
    if port and len(sys.argv) >= 2 and sys.argv[1] == "runserver":
        has_addr = any(not arg.startswith("-") for arg in sys.argv[2:])
        if not has_addr:
            sys.argv.append(port)

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
