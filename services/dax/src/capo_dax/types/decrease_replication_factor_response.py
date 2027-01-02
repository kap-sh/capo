"""Generated from Smithy shape ``com.amazonaws.dax#DecreaseReplicationFactorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.cluster


class DecreaseReplicationFactorResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_dax.types.cluster.Cluster"]
    """<p>A description of the DAX cluster, after you have decreased its replication factor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DecreaseReplicationFactorResponse:
    out: DecreaseReplicationFactorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Cluster") is not None:
        import capo_dax.types.cluster

        out["cluster"] = capo_dax.types.cluster._deserialize_aws_json_1_1(
            data["Cluster"]
        )
    return out
