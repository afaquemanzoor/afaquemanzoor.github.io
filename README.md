# afaquemanzoor.org

Personal academic website of Dr. Afaque Manzoor, Senior Lecturer in Mechanical Engineering and Materials Science at Washington University in St. Louis.

The site is built with Jekyll (based on the AcademicPages template) and is published automatically by GitHub Pages whenever a change is saved to the `master` branch.

## Where things live

| What | Where |
|---|---|
| Home page | `_pages/about.html` |
| CV page | `_pages/cv.html` |
| Teaching page | `_pages/teaching.html` |
| Publications page | `_pages/publications.html` |
| News page | `_pages/talks.html` |
| News stories | `_posts/` (one file per story, named `YYYY-MM-DD-title`) |
| Papers | `_publications/` (one file per paper) |
| Paper detail page design | `_layouts/publication.html` |
| Photo galleries | `_data/galleries.yml` and `_includes/photo-gallery.html` |
| Shared page styles | `_includes/cv-style.html` |
| Top menu | `_data/navigation.yml` |
| Site settings, sidebar details | `_config.yml` |
| Footer | `_includes/footer.html` |

## Adding a paper

Create a file in `_publications/` with these fields: `title`, `collection: publications`, `permalink`, `date`, `topic` (robotics, sensors, biomedical, energy, or ai), `pubtype` (journal, review, conference, or preprint), `venue`, `authors`, `paperurl`, `teaser` (full figure), `thumb` (small figure in `images/papers/web/`), and `excerpt` (short summary).

## Adding a news story

Create a file in `_posts/` named `YYYY-MM-DD-short-title.md` (or `.html` if it has a photo gallery) with `title`, `date`, `categories: [talks]`, an optional `image`, and an `excerpt`. Put a small copy of the image in `images/thumbs/` with the same path so the News page loads quickly.
