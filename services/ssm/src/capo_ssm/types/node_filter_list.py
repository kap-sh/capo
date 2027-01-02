"""Generated from Smithy shape ``com.amazonaws.ssm#NodeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.node_filter

NodeFilterList: TypeAlias = list["capo_ssm.types.node_filter.NodeFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NodeFilterList) -> list:
    import capo_ssm.types.node_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.node_filter._serialize_aws_json_1_1(item))
    return out
