"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_type_filter

CapabilityTypeFilterList: TypeAlias = list[
    "capo_coda.types.capability_type_filter.CapabilityTypeFilter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilityTypeFilterList) -> list:
    import capo_coda.types.capability_type_filter

    out: list = []
    for item in value:
        out.append(capo_coda.types.capability_type_filter.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> CapabilityTypeFilterList:
    import capo_coda.types.capability_type_filter

    out: CapabilityTypeFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.capability_type_filter.deserialize_aws_json_1_0(item)
        )
    return out
