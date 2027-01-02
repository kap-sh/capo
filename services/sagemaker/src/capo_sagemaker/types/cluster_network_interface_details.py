"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterNetworkInterfaceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_interface_type


class ClusterNetworkInterfaceDetails(TypedDict, closed=True):
    interface_type: NotRequired[
        "capo_sagemaker.types.cluster_interface_type.ClusterInterfaceType"
    ]
    """<p>The type of network interface for the instance group. Valid values are <code>efa</code> and <code>efa-only</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterNetworkInterfaceDetails:
    out: ClusterNetworkInterfaceDetails = {}  # type: ignore[typeddict-item]
    if data.get("InterfaceType") is not None:
        import capo_sagemaker.types.cluster_interface_type

        out["interface_type"] = (
            capo_sagemaker.types.cluster_interface_type._deserialize_aws_json_1_1(
                data["InterfaceType"]
            )
        )
    return out
