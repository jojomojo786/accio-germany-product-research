#!/bin/bash
# Usage: fetch_tmpfile.sh <tmpfiles_page_url> <dest_path>
# Resolves the tokenised direct-download link from a tmpfiles.org page and downloads it.
set -e
URL="$1"
DEST="$2"
PAGE=$(curl -sL -m 30 -A "Mozilla/5.0" "$URL")
LINK=$(printf '%s' "$PAGE" | grep -oE 'https://tmpfiles\.org/dl/[^"]+' | head -1)
if [ -z "$LINK" ]; then echo "no direct link found" >&2; exit 1; fi
curl -sL -m 60 -A "Mozilla/5.0" -o "$DEST" "$LINK"
ls -la "$DEST"
file "$DEST"
