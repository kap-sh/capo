"""Generated from Smithy shape ``com.amazonaws.coda#GrantStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.grant_status_filter

GrantStatusFilterList: TypeAlias = list[
    "capo_coda.types.grant_status_filter.GrantStatusFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GrantStatusFilterList) -> list:
    import capo_coda.types.grant_status_filter

    out: list = []
    for item in value:
        out.append(capo_coda.types.grant_status_filter._serialize_aws_json_1_0(item))
    return out
