default:
    @just --list

# serve the docs locally with live reload
serve:
    mkdocs serve

# strict build (same as CI)
build:
    mkdocs build --strict

# remove built output
clean:
    rm -rf site

# check every image link in docs/ resolves to a file
verify:
    python3 scripts/verify.py
