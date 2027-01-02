"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.specialization_type_detail

SpecializationTypeList: TypeAlias = list[
    "capo_marketplace_discovery.types.specialization_type_detail.SpecializationTypeDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpecializationTypeList:
    import capo_marketplace_discovery.types.specialization_type_detail

    out: SpecializationTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.specialization_type_detail._deserialize_json(
                item
            )
        )
    return out
