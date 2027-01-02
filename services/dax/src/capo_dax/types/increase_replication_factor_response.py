"""Generated from Smithy shape ``com.amazonaws.dax#IncreaseReplicationFactorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.cluster


class IncreaseReplicationFactorResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_dax.types.cluster.Cluster"]
    """<p>A description of the DAX cluster, with its new replication factor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IncreaseReplicationFactorResponse:
    out: IncreaseReplicationFactorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Cluster") is not None:
        import capo_dax.types.cluster

        out["cluster"] = capo_dax.types.cluster._deserialize_aws_json_1_1(
            data["Cluster"]
        )
    return out
