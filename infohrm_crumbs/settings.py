from infohrm.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "infohrm_crumbs.context_processors.breadcrumbs",
)
