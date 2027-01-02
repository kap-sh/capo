"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentUpdateNetworkConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.optional_network_connector_arn


class EnvironmentUpdateNetworkConfigRequest(TypedDict, closed=True):
    build_network_connector_arn: NotRequired[
        "capo_amplifygen3.types.optional_network_connector_arn.OptionalNetworkConnectorArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the network connector used for VPC access during builds. Set an empty value to remove it.</p>"""
    compute_network_connector_arn: NotRequired[
        "capo_amplifygen3.types.optional_network_connector_arn.OptionalNetworkConnectorArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime. Set an empty value to remove it.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentUpdateNetworkConfigRequest) -> dict:
    out: dict = {}
    if "build_network_connector_arn" in value:
        out["BuildNetworkConnectorArn"] = value["build_network_connector_arn"]
    if "compute_network_connector_arn" in value:
        out["ComputeNetworkConnectorArn"] = value["compute_network_connector_arn"]
    return out
