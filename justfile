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
