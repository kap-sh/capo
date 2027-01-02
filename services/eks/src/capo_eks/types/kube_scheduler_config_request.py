"""Generated from Smithy shape ``com.amazonaws.eks#KubeSchedulerConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.node_resources_fit_config


class KubeSchedulerConfigRequest(TypedDict, closed=True):
    node_resources_fit: NotRequired[
        "capo_eks.types.node_resources_fit_config.NodeResourcesFitConfig"
    ]
    """<p>The node resource fit scoring configuration for the scheduler.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KubeSchedulerConfigRequest) -> dict:
    out: dict = {}
    if "node_resources_fit" in value:
        import capo_eks.types.node_resources_fit_config

        out["nodeResourcesFit"] = (
            capo_eks.types.node_resources_fit_config._serialize_json(
                value["node_resources_fit"]
            )
        )
    return out
