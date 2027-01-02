"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateIntegrationConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.integration_arn


class CreateIntegrationConnectionRequest(TypedDict, closed=True):
    integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn"
    """<p>The Amazon Resource Name (ARN) of the integration configuration to connect.</p>"""
    environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment to connect the integration to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateIntegrationConnectionRequest) -> dict:
    out: dict = {}
    out["IntegrationArn"] = value["integration_arn"]
    out["EnvironmentArn"] = value["environment_arn"]
    return out
