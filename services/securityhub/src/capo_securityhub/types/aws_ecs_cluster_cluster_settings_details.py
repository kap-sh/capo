"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsClusterClusterSettingsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsClusterClusterSettingsDetails(TypedDict, closed=True):
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the setting. The valid value is <code>containerInsights</code>.</p>"""
    value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The value of the setting. Valid values are <code>disabled</code> or <code>enabled</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsClusterClusterSettingsDetails) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> AwsEcsClusterClusterSettingsDetails:
    out: AwsEcsClusterClusterSettingsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
