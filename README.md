# K.L. Dental website (kldental.in)

Static site. No server, no dependencies.

    src/            page content, shared layout, build and check scripts
    assets/css|js   one stylesheet, one script
    assets/img/     brand/ doctor/ clinic/
    */index.html    generated pages (do not edit by hand)

## Change something

1. Edit `src/pages/<page>.html` (or `src/layout.html` for header and footer).
2. `python3 src/check.py` (builds the pages, then checks them)
3. Preview: `python3 -m http.server`, then open http://localhost:8000
4. Commit both `src/` and the generated files.

Link preview picture: edit the text in `src/make_share.py`, then run it (needs `pip install pillow`).

New image: put it in `assets/img/...`, add its width and height to `src/image-sizes.json`,
then use `{{img folder/name.webp|Description of the photo}}`.
