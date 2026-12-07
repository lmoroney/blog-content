#!/bin/bash
# Build the Jekyll site and deploy it to Firebase Hosting.
# Run from anywhere:  ~/Documents/GitHub/blog-content/_automation/deploy.sh
set -e
cd "$(dirname "$0")/.."
bundle exec jekyll build
firebase deploy --only hosting
