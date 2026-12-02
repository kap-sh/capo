"""Generated from Smithy shape ``com.amazonaws.assurance#ActivityAggregationLevelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.activity_aggregation_level

ActivityAggregationLevelList: TypeAlias = list[
    "capo_assurance.types.activity_aggregation_level.ActivityAggregationLevel"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ActivityAggregationLevelList) -> list:
    import capo_assurance.types.activity_aggregation_level

    out: list = []
    for item in value:
        out.append(capo_assurance.types.activity_aggregation_level.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ActivityAggregationLevelList:
    import capo_assurance.types.activity_aggregation_level

    out: ActivityAggregationLevelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.activity_aggregation_level.deserialize_cbor(item)
        )
    return out
