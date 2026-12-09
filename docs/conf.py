# Configuration file for the Sphinx documentation builder.
# eGovERA Solution Architecture Framework

project = 'eGovERA Solution Architecture Framework'
copyright = '2026, European Commission, DIGIT'
html_show_sphinx = False
author = 'Interoperability Architecture Solutions Action'
# Release of this framework document (the text)
release = '1.0.0'
# Version of the EIRA and eGovERA models that this framework applies to.
# Shown below the search box in the sidebar (see _templates/layout.html) and
# in the text through |eira-version|. Change it here only.
version = '7.0.0'
rst_epilog = f"""
.. |eira-version| replace:: v{version}
"""

extensions = ['sphinx.ext.autosectionlabel',
    'sphinx.ext.githubpages',]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# Avoid duplicate label warnings for common section names across files
autosectionlabel_prefix_document = True

# Number figures and tables automatically across the whole framework
numfig = True
numfig_secnum_depth = 0
numfig_format = {'figure': 'Figure %s', 'table': 'Table %s'}

html_theme = 'sphinx_rtd_theme'
# No "View page source" link in the page header, and no copies of the sources
html_show_sourcelink = False
html_copy_source = False
# "Report an issue" link in the footer (see _templates/footer.html):
# the SAF work items on code.europa.eu
html_context = {
    'issues_url': 'https://code.europa.eu/eira/iop-arch-solutions-documentation/solution-architecture-framework-saf/-/work_items?sort=created_date&state=opened&first_page_size=20',
}
# Browser tab title: say which release of the framework this is
html_title = f'{project} – release {release}'
html_logo = 'images/media/logo.png'
html_static_path = ['_static']
html_css_files = ['custom.css']

html_theme_options = {
    'analytics_anonymize_ip': False,
    'logo_only': False,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': True,
    'vcs_pageview_mode': '',
    'style_nav_header_background': '#1F6696',
    # Toc options
    'collapse_navigation': True,
    'sticky_navigation': True,
    'navigation_depth': 4,
    'includehidden': True,
    'titles_only': False,
}
