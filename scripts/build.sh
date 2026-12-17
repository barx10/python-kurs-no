#!/bin/bash

set -eux

### Collect all files to deploy to the folder 'dist'

# Delete any past files and create a fresh folder
rm -rf dist || true
mkdir -p dist/course/

# Generate various files with Python scripts, placing many of them inside the frontend folder
poetry run python -m translations.generate_po_file
poetry run python -m scripts.generate_static_files

# Build the react app in the frontend folder, 'compiling' JS and CSS, and copy the result into the dist folder
cd frontend
REACT_APP_PRECACHE=1 REACT_APP_LANGUAGE=${FUTURECODER_LANGUAGE:-no} CI=false npm run build
cd ..
cp -r frontend/course/* dist/course/

# Build the CSS in the homepage folder and copy the result into the dist folder
npx -y --package=sass -- sass homepage/static/css
cp -r homepage/* dist/

# Fyll inn nettstedets adresse i delingsbildene (Open Graph). Sett SITE_URL for eget domene.
SITE_URL="${SITE_URL:-https://${VERCEL_PROJECT_PRODUCTION_URL:-${VERCEL_URL:-localhost}}}"
SITE_URL="${SITE_URL%/}"
grep -rl "__SITE_URL__" dist --include=*.html | xargs -r sed -i "s|__SITE_URL__|${SITE_URL}|g"
