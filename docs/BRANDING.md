# Change the application branding

Edit **`hospital_project/branding.py`** to change the application's runtime
identity. Page titles, navigation, login, footer, and favicon read from that
file through the shared context processor.

| Setting | Purpose |
| --- | --- |
| `APP_NAME` | Name used in page titles, accessible logo text, and footer. |
| `APP_DESCRIPTION` | Description shown in the footer. |
| `COPYRIGHT_NOTICE` | Footer copyright wording. |
| `APP_LOGO` | Logo-only image, used when no wordmark is configured. |
| `APP_LOGO_DARK` | Dark-background logo path, available for future dark surfaces. |
| `APP_WORDMARK` | Optional complete logo artwork, including its drawn name. |
| `APP_WORDMARK_DARK` | Dark-background wordmark path, available to templates. |
| `APP_FAVICON` | Browser icon. If empty, the app uses `APP_LOGO`. |

Asset paths are relative to `static/`, for example `images/my-logo.svg`.
Add the image files first, then update the paths in the configuration.
The current app has light surfaces; it does not automatically switch the app
theme or use the dark-background variants.

## Reuse for another project

For a logo without embedded lettering, configure a new name and logo and leave
the wordmark empty. The shared brand component will render the logo alongside
the configured name automatically:

```python
APP_NAME = 'Example Clinic'
APP_DESCRIPTION = 'Clinic Management System'
COPYRIGHT_NOTICE = 'All rights reserved.'
APP_LOGO = 'images/example-logo.svg'
APP_LOGO_DARK = ''
APP_WORDMARK = ''
APP_WORDMARK_DARK = ''
APP_FAVICON = 'images/example-icon.svg'
```

If you supply a full wordmark, its lettering is part of the image. Changing
`APP_NAME` cannot rewrite that artwork; replace `APP_WORDMARK` with matching
artwork or leave it empty to use the text-based name. CareDesk currently uses
its supplied full wordmark.

Restart the server if needed and refresh with `Ctrl+Shift+R`. Browsers can cache
favicons separately; reopen the tab if the old icon remains.

The README, reports, and screenshots are static documents. They do not execute
Python configuration and must be updated separately when rebranding a project.

## Implementation locations

- Configuration: `hospital_project/branding.py`
- Template values: `hospital_project/context_processors.py`
- Shared logo rendering: `templates/includes/brand.html`
- Favicon and footer: `templates/base.html`
- Logo layout: `static/css/workspace.css`

Run the branding and workspace checks from Git Bash:

```bash
./.venv/Scripts/python.exe manage.py test accounts
```
