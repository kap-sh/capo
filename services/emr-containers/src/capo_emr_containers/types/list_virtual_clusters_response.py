"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListVirtualClustersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.next_token
    import capo_emr_containers.types.virtual_clusters


class ListVirtualClustersResponse(TypedDict, closed=True):
    virtual_clusters: NotRequired[
        "capo_emr_containers.types.virtual_clusters.VirtualClusters"
    ]
    """<p>This output lists the specified virtual clusters.</p>"""
    next_token: NotRequired["capo_emr_containers.types.next_token.NextToken"]
    """<p>This output displays the token for the next set of virtual clusters.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVirtualClustersResponse:
    out: ListVirtualClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("virtualClusters") is not None:
        import capo_emr_containers.types.virtual_clusters

        out["virtual_clusters"] = (
            capo_emr_containers.types.virtual_clusters._deserialize_json(
                data["virtualClusters"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
