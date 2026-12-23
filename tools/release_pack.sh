#!/usr/bin/env bash
# Replace the PopTracker pack of a published release with the one that shows the room minimaps (issue #105, D49).
# CI has no ROM, so it publishes grey boxes. The minimaps come from the ROM and never go into Git.
#   tools/release_pack.sh vX.Y.Z|dev [--dry-run]     (ROM: the research copy, see research/scripts/paths.py)
# Every push to main rebuilds "dev" with the grey pack: run this again afterwards.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

tag=${1:?usage: tools/release_pack.sh vX.Y.Z|dev [--dry-run]}
python=${ARCHIPELAGO:-$HOME/Coding/ArchipelagoRom/Archipelago}/.venv/bin/python
name=inazuma_eleven_3_poptracker.zip

# The pack is made from the world's data: they must be those of the release ("dev" moves, so ask GitHub).
git fetch --quiet --force origin "refs/tags/$tag:refs/tags/$tag"
commit=$(git rev-parse "$tag^{commit}")
if ! git diff --quiet "$commit" -- 'worlds/inazuma_eleven_3/*.py' worlds/inazuma_eleven_3/archipelago.json \
    tools/poptracker_pins.json; then
  echo "The world here is not the one of $tag: check out $tag first." >&2
  exit 1
fi

research/.venv/bin/python research/scripts/minimaps.py render build/tracker_assets/minimaps
"$python" tools/build_poptracker.py --require-minimaps
"$python" tools/check_poptracker.py
mkdir -p build/release
cp build/poptracker/inazuma_eleven_3.zip "build/release/$name"
if [[ "${2:-}" == "--dry-run" ]]; then
  echo "Not published: build/release/$name"
  exit 0
fi
gh release upload "$tag" "build/release/$name" --clobber
echo "Pack of $tag replaced."
