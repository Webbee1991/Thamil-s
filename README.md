# Chenthamil Selvan — Project Management & Business Transformation

[Portfolio](https://webbee1991.github.io/Thamil-s/) · [Online résumé](https://webbee1991.github.io/Thamil-s/resume.html) · [Download PDF](https://webbee1991.github.io/Thamil-s/Thamil_Resume.pdf)

The homepage presents six Maersk projects, project and people leadership, delivery practices, work history and credentials. The contact reduction chart reports regional results. The U.S. pilot separately tracks email contacts per shipment.

## Updating the résumé

1. Replace `Thamil_Resume.pdf` with the approved PDF under the same name. Keep its portfolio link and QR code pointed at the site root.
2. Update the accessible text in `resume.html` to match the new document. Check that both pages use the same target for PDF downloads.
3. Run `python scripts/build_resume.py` to check the PDF and the links. This validation step keeps the supplied PDF intact.
4. Check the headline, contact details and project descriptions on `index.html` and update the sitemap dates when the pages change.

The publishing workflow runs on the main branch. It builds the portrait and link preview with `scripts/build_assets.py`, validates the résumé, and packages the public site for GitHub Pages. The Pages artifact includes the two pages, the approved PDF, the portrait, the social preview, the sitemap, robots.txt and the 404 page.
