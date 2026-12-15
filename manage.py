#!/usr/bin/env python
# Loyiha: DRF Media va Hujjatlar Yuklash/Validatsiya Servisi
# Muallif: Ro‘zimboyev Feruzbek Dilmurod o‘g‘li (1004-guruh, 10-sinf)
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
