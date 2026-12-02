"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#GetConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.configuration_content


class GetConfigurationResponse(TypedDict, closed=True):
    content: (
        "capo_appconfigcloudextension.types.configuration_content.ConfigurationContent"
    )
    """The deployed configuration's content. For a feature flag profile, the flags rendered as JSON without request context."""
    content_type: "str"
    """The content type of the deployed configuration, such as application/json."""
    revision: "str"
    """A value that changes whenever the served content changes. Compare it with an earlier value to detect a change."""
    version_label: NotRequired["str"]
    """The label of the deployed configuration version, present only when the version has a label."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetConfigurationResponse) -> dict:
    out: dict = {}
    import capo_appconfigcloudextension.types.configuration_content

    out["content"] = (
        capo_appconfigcloudextension.types.configuration_content.serialize_aws_json_1_1(
            value["content"]
        )
    )
    out["contentType"] = value["content_type"]
    out["revision"] = value["revision"]
    if "version_label" in value:
        out["versionLabel"] = value["version_label"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetConfigurationResponse:
    out: GetConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_appconfigcloudextension.types.configuration_content

        out["content"] = (
            capo_appconfigcloudextension.types.configuration_content.deserialize_aws_json_1_1(
                data["content"]
            )
        )
    else:
        out["content"] = b""
    if data.get("contentType") is not None:
        out["content_type"] = data["contentType"]
    else:
        out["content_type"] = ""
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = ""
    if data.get("versionLabel") is not None:
        out["version_label"] = data["versionLabel"]
    return out
