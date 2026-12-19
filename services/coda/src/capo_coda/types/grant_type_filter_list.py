"""Generated from Smithy shape ``com.amazonaws.coda#GrantTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.grant_type_filter

GrantTypeFilterList: TypeAlias = list[
    "capo_coda.types.grant_type_filter.GrantTypeFilter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GrantTypeFilterList) -> list:
    import capo_coda.types.grant_type_filter

    out: list = []
    for item in value:
        out.append(capo_coda.types.grant_type_filter.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> GrantTypeFilterList:
    import capo_coda.types.grant_type_filter

    out: GrantTypeFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.grant_type_filter.deserialize_aws_json_1_0(item))
    return out
