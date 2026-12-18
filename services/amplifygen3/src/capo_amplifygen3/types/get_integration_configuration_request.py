"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetIntegrationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_name


class GetIntegrationConfigurationRequest(TypedDict, closed=True):
    integration_name: "capo_amplifygen3.types.integration_name.IntegrationName"
    """<p>The name of the integration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntegrationConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIntegrationConfigurationRequest:
    out: GetIntegrationConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationName") is not None:
        out["integration_name"] = data["IntegrationName"]
    else:
        out["integration_name"] = ""
    return out
