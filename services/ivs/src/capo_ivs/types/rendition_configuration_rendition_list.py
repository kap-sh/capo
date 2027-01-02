"""Generated from Smithy shape ``com.amazonaws.ivs#RenditionConfigurationRenditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.rendition_configuration_rendition

RenditionConfigurationRenditionList: TypeAlias = list[
    "capo_ivs.types.rendition_configuration_rendition.RenditionConfigurationRendition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RenditionConfigurationRenditionList) -> list:
    import capo_ivs.types.rendition_configuration_rendition

    out: list = []
    for item in value:
        out.append(
            capo_ivs.types.rendition_configuration_rendition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RenditionConfigurationRenditionList:
    import capo_ivs.types.rendition_configuration_rendition

    out: RenditionConfigurationRenditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs.types.rendition_configuration_rendition._deserialize_json(item)
        )
    return out
