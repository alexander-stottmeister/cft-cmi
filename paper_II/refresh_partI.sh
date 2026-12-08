#!/bin/sh
# Copy the aux file of Paper I so that xr resolves the labels I-... in Paper II.
cd "$(dirname "$0")" && cp ../paper_I/build/main.aux PartI.aux
