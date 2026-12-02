"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AdditionalResourcesAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.additional_resources_alternative

AdditionalResourcesAlternativeList: TypeAlias = list[
    "capo_marketplace_catalog.types.additional_resources_alternative.AdditionalResourcesAlternative"
]


# --- restJson1 ser/de ---
def serialize_json(value: AdditionalResourcesAlternativeList) -> list:
    import capo_marketplace_catalog.types.additional_resources_alternative

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.additional_resources_alternative.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> AdditionalResourcesAlternativeList:
    import capo_marketplace_catalog.types.additional_resources_alternative

    out: AdditionalResourcesAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.additional_resources_alternative.deserialize_json(
                item
            )
        )
    return out
