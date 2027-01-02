"""Generated from Smithy shape ``com.amazonaws.health#eventTypeCategoryList2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_type_category

eventTypeCategoryList2: TypeAlias = list[
    "capo_health.types.event_type_category.eventTypeCategory"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: eventTypeCategoryList2) -> list:
    import capo_health.types.event_type_category

    out: list = []
    for item in value:
        out.append(capo_health.types.event_type_category._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: eventTypeCategoryList2) -> list:
    import capo_health.types.event_type_category

    out: list = []
    for item in value:
        out.append(capo_health.types.event_type_category._serialize_cbor(item))
    return out
