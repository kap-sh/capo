"""Generated from Smithy shape ``com.amazonaws.emr#ClusterStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.cluster_state

ClusterStateList: TypeAlias = list["capo_emr.types.cluster_state.ClusterState"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterStateList) -> list:
    import capo_emr.types.cluster_state

    out: list = []
    for item in value:
        out.append(capo_emr.types.cluster_state._serialize_aws_json_1_1(item))
    return out
