"""Generated from Smithy shape ``com.amazonaws.pcs#CreateClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.cluster


class CreateClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_pcs.types.cluster.Cluster"]
    """<p>The cluster resource.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateClusterResponse:
    out: CreateClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_pcs.types.cluster

        out["cluster"] = capo_pcs.types.cluster._deserialize_aws_json_1_0(
            data["cluster"]
        )
    return out
