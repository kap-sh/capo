"""Generated from Smithy shape ``com.amazonaws.coda#DelegationStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_status_filter

DelegationStatusFilterList: TypeAlias = list[
    "capo_coda.types.delegation_status_filter.DelegationStatusFilter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationStatusFilterList) -> list:
    import capo_coda.types.delegation_status_filter

    out: list = []
    for item in value:
        out.append(
            capo_coda.types.delegation_status_filter.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> DelegationStatusFilterList:
    import capo_coda.types.delegation_status_filter

    out: DelegationStatusFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.delegation_status_filter.deserialize_aws_json_1_0(item)
        )
    return out
