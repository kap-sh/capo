"""Generated from Smithy shape ``com.amazonaws.coda#GrantStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.grant_status_filter

GrantStatusFilterList: TypeAlias = list[
    "capo_coda.types.grant_status_filter.GrantStatusFilter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GrantStatusFilterList) -> list:
    import capo_coda.types.grant_status_filter

    out: list = []
    for item in value:
        out.append(capo_coda.types.grant_status_filter.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> GrantStatusFilterList:
    import capo_coda.types.grant_status_filter

    out: GrantStatusFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.grant_status_filter.deserialize_aws_json_1_0(item))
    return out
