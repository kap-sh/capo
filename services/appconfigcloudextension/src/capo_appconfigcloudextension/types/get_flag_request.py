"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#GetFlagRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.configuration_identifier
    import capo_appconfigcloudextension.types.flag_key
    import capo_appconfigcloudextension.types.identifier
    import capo_appconfigcloudextension.types.request_context


class GetFlagRequest(TypedDict, closed=True):
    application: "capo_appconfigcloudextension.types.identifier.Identifier"
    """The name or ID of the AWS AppConfig application."""
    environment: "capo_appconfigcloudextension.types.identifier.Identifier"
    """The name or ID of the AWS AppConfig environment the configuration is deployed to."""
    configuration: "capo_appconfigcloudextension.types.configuration_identifier.ConfigurationIdentifier"
    """The name or ID of the feature flag configuration profile."""
    flag: "capo_appconfigcloudextension.types.flag_key.FlagKey"
    """The key of the flag to return."""
    context: NotRequired[
        "capo_appconfigcloudextension.types.request_context.RequestContext"
    ]
    """The request context that the flag's variant rules are evaluated against."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetFlagRequest) -> dict:
    out: dict = {}
    out["application"] = value["application"]
    out["environment"] = value["environment"]
    out["configuration"] = value["configuration"]
    out["flag"] = value["flag"]
    if "context" in value:
        import capo_appconfigcloudextension.types.request_context

        out["context"] = (
            capo_appconfigcloudextension.types.request_context.serialize_aws_json_1_1(
                value["context"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetFlagRequest:
    out: GetFlagRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("flag") is not None:
        out["flag"] = data["flag"]
    else:
        out["flag"] = ""
    if data.get("context") is not None:
        import capo_appconfigcloudextension.types.request_context

        out["context"] = (
            capo_appconfigcloudextension.types.request_context.deserialize_aws_json_1_1(
                data["context"]
            )
        )
    return out
