"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#DescribeClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.cluster


class DescribeClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_route53_recovery_control_config.types.cluster.Cluster"]
    """<p>The cluster for the DescribeCluster request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeClusterResponse:
    out: DescribeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("Cluster") is not None:
        import capo_route53_recovery_control_config.types.cluster

        out["cluster"] = (
            capo_route53_recovery_control_config.types.cluster._deserialize_json(
                data["Cluster"]
            )
        )
    return out
