"""Generated from Smithy shape ``com.amazonaws.opensearch#ClusterConfigStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.cluster_config
    import capo_opensearch.types.option_status


class ClusterConfigStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.cluster_config.ClusterConfig"
    """<p>Cluster configuration options for the specified domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of cluster configuration options for the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterConfigStatus:
    out: ClusterConfigStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.cluster_config

        out["options"] = capo_opensearch.types.cluster_config._deserialize_json(
            data["Options"]
        )
    else:
        raise DeserializationError("ClusterConfigStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("ClusterConfigStatus.status required")
    return out
