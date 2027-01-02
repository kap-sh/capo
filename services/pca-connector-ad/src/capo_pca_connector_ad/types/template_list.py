"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.template_summary

TemplateList: TypeAlias = list[
    "capo_pca_connector_ad.types.template_summary.TemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateList:
    import capo_pca_connector_ad.types.template_summary

    out: TemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pca_connector_ad.types.template_summary._deserialize_json(item))
    return out
