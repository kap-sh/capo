"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateIntegrationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_arn


class CreateIntegrationConfigurationResponse(TypedDict, closed=True):
    integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn"
    """<p>The Amazon Resource Name (ARN) of the integration configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateIntegrationConfigurationResponse) -> dict:
    out: dict = {}
    out["IntegrationArn"] = value["integration_arn"]
    return out


def deserialize_json(data: dict) -> CreateIntegrationConfigurationResponse:
    out: CreateIntegrationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationArn") is not None:
        out["integration_arn"] = data["IntegrationArn"]
    else:
        out["integration_arn"] = ""
    return out
