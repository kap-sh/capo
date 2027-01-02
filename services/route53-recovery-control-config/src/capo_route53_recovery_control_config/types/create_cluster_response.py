"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#CreateClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.cluster


class CreateClusterResponse(TypedDict, closed=True):
    cluster: NotRequired["capo_route53_recovery_control_config.types.cluster.Cluster"]
    """<p>The cluster that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateClusterResponse:
    out: CreateClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("Cluster") is not None:
        import capo_route53_recovery_control_config.types.cluster

        out["cluster"] = (
            capo_route53_recovery_control_config.types.cluster._deserialize_json(
                data["Cluster"]
            )
        )
    return out
