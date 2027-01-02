"""Generated from Smithy shape ``com.amazonaws.eks#ConnectorConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.connector_config_provider
    import capo_eks.types.string


class ConnectorConfigRequest(TypedDict, closed=True):
    role_arn: "capo_eks.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the role that is authorized to request the connector configuration.</p>"""
    provider: "capo_eks.types.connector_config_provider.ConnectorConfigProvider"
    """<p>The cloud provider for the target cluster to connect.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorConfigRequest) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    import capo_eks.types.connector_config_provider

    out["provider"] = capo_eks.types.connector_config_provider._serialize_json(
        value["provider"]
    )
    return out
