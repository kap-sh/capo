"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#InstanceNetworkPerformanceOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.bandwidth_weighting_enum


class InstanceNetworkPerformanceOptionsRequest(TypedDict, closed=True):
    bandwidth_weighting: NotRequired[
        "capo_workspaces_instances.types.bandwidth_weighting_enum.BandwidthWeightingEnum"
    ]
    """<p>Defines bandwidth allocation strategy for network interfaces.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceNetworkPerformanceOptionsRequest) -> dict:
    out: dict = {}
    if "bandwidth_weighting" in value:
        import capo_workspaces_instances.types.bandwidth_weighting_enum

        out["BandwidthWeighting"] = (
            capo_workspaces_instances.types.bandwidth_weighting_enum._serialize_aws_json_1_0(
                value["bandwidth_weighting"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceNetworkPerformanceOptionsRequest) -> dict:
    out: dict = {}
    if "bandwidth_weighting" in value:
        import capo_workspaces_instances.types.bandwidth_weighting_enum

        out["BandwidthWeighting"] = (
            capo_workspaces_instances.types.bandwidth_weighting_enum._serialize_cbor(
                value["bandwidth_weighting"]
            )
        )
    return out
