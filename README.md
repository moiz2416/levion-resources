# Levion Resources

Open index.html or serve the repository root. No build dependencies. Edit shared templates and service copy in _build/build.py, run python3 _build/build.py and commit the resulting HTML. Styles and interactions live in assets/site.css and assets/site.js. The two wordmarks are supplied by Levion. Office scenes are illustrative AI-generated images. Archivo is distributed with assets/OFL.txt.

## Launch on Netlify
1. In the Netlify account that owns tiny-sopapillas-c489be, confirm the project and the current production branch before merging. Connect moiz2416/levion-resources with access limited to this repository. Use the root directory and the committed netlify.toml. Preview the redesign branch before switching production to the updated main.
2. By default the form opens an email draft. Enable Netlify form detection and redeploy. Confirm consultation appears under Forms. Add an email notification for this form to info@levionresources.com. Set the build environment variable LEVION_FORMS to enabled and rebuild to switch to direct submissions. Manual ZIP uploads skip the build switch.
3. Test with non-sensitive details. Verify the confirmation page, the Forms entry and the actual notification in the inbox. If delivery fails, unset LEVION_FORMS and redeploy to restore email drafts.
4. In Domain management add www.levionresources.com and levionresources.com. At the existing DNS provider use the records Netlify specifies for this project. Preserve Microsoft 365 MX, TXT, DKIM, DMARC and autodiscover records. Set www as primary, verify HTTPS, the root redirect, contact delivery and email operation. Keep the previous deploy for rollback.
