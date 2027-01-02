"""Generated from Smithy shape ``com.amazonaws.ecs#DeleteClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.cluster


class DeleteClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_ecs.types.cluster.Cluster"]
    """<p>The full description of the deleted cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteClusterResponse:
    out: DeleteClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("cluster") is not None:
        import capo_ecs.types.cluster

        out["cluster"] = capo_ecs.types.cluster._deserialize_aws_json_1_1(
            data["cluster"]
        )
    return out
