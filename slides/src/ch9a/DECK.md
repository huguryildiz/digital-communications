# Deck 9A · published

| Field | Value |
| --- | --- |
| Title | EE 413 · Ch. 9A · Signal Space and Optimum Receivers |
| Slug | 08e592c7-9d2b-446c-ac8f-48396960fd1f |
| Version | 1797365436-f545 |
| URL | https://claude.ai/artifact/26ijEHrAFc95ALPXDvTTci |
| Slides | 123 |
| Files | 503 of the 512 allowed (deck.json, deck.css, 123 slides, 378 drawings) |
| Cover logo | asset /_blob/a24a855c036aa2509881da9c4e28289f, pinned top right of `cover.html` |

The artifact is private to its owner until it is shared.

To republish: rebuild with `src/ch9a/build.sh convert`, copy only the drawings the slides
reference from `out/c9a_slides/svg/` to `out/c9a_slides/project/ds/figs/assets/` (the `svg/` folder
also keeps stale drawings, which would break the 512-file limit), add the logo `<img>` to the
converted cover again, and send the changed files with `publish_files` in patch mode, at most 256
files a call, and list drawings no slide references any more in `remove`.
