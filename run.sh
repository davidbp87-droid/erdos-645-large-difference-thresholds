#!/bin/sh
set -e
nice -n 10 python3 solver645.py
nice -n 10 python3 verify_independent.py
