"""Generated from Smithy shape ``com.amazonaws.emrcontainers#DescribeVirtualClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.virtual_cluster


class DescribeVirtualClusterResponse(TypedDict, closed=True):
    virtual_cluster: NotRequired[
        "capo_emr_containers.types.virtual_cluster.VirtualCluster"
    ]
    """<p>This output displays information about the specified virtual cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVirtualClusterResponse:
    out: DescribeVirtualClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("virtualCluster") is not None:
        import capo_emr_containers.types.virtual_cluster

        out["virtual_cluster"] = (
            capo_emr_containers.types.virtual_cluster._deserialize_json(
                data["virtualCluster"]
            )
        )
    return out
