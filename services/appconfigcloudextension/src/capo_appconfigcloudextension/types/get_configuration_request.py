"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#GetConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.configuration_identifier
    import capo_appconfigcloudextension.types.identifier


class GetConfigurationRequest(TypedDict, closed=True):
    application: "capo_appconfigcloudextension.types.identifier.Identifier"
    """The name or ID of the AWS AppConfig application."""
    environment: "capo_appconfigcloudextension.types.identifier.Identifier"
    """The name or ID of the AWS AppConfig environment the configuration is deployed to."""
    configuration: "capo_appconfigcloudextension.types.configuration_identifier.ConfigurationIdentifier"
    """The name or ID of the AWS AppConfig configuration profile."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetConfigurationRequest) -> dict:
    out: dict = {}
    out["application"] = value["application"]
    out["environment"] = value["environment"]
    out["configuration"] = value["configuration"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetConfigurationRequest:
    out: GetConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        out["application"] = data["application"]
    else:
        out["application"] = ""
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("configuration") is not None:
        out["configuration"] = data["configuration"]
    else:
        out["configuration"] = ""
    return out
