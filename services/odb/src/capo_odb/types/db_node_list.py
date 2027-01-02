"""Generated from Smithy shape ``com.amazonaws.odb#DbNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.db_node_summary

DbNodeList: TypeAlias = list["capo_odb.types.db_node_summary.DbNodeSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbNodeList:
    import capo_odb.types.db_node_summary

    out: DbNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.db_node_summary._deserialize_aws_json_1_0(item))
    return out
