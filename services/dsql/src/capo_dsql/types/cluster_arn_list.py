"""Generated from Smithy shape ``com.amazonaws.dsql#ClusterArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dsql.types.cluster_arn

ClusterArnList: TypeAlias = list["capo_dsql.types.cluster_arn.ClusterArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: ClusterArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ClusterArnList:
    return [item for item in data if item is not None]
