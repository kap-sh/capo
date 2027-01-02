"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TemplateNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.template_name

TemplateNameList: TypeAlias = list[
    "capo_pca_connector_ad.types.template_name.TemplateName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TemplateNameList:
    return [item for item in data if item is not None]
