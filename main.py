#!/usr/bin/env python3
"""Write the best one-line printer excuse to /output/entry.txt."""

EXCUSE = (
    "My printer waited until page 47 of 48, swallowed the last sheet "
    "whole, and flashed 'PC LOAD LETTER' like my 9 a.m. deadline "
    "was just a rumor."
)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE + "\n")
