"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ConfigurationIssue``."""

from typing_extensions import NotRequired, TypedDict


class ConfigurationIssue(TypedDict, closed=True):
    configuration_name: NotRequired["str"]
    """<p>The name of the configuration setting that is in conflict.</p>"""
    expected_value: NotRequired["str"]
    """<p>The configuration value that AWS Network Security Manager expected.</p>"""
    actual_value: NotRequired["str"]
    """<p>The configuration value that was found on the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationIssue:
    out: ConfigurationIssue = {}  # type: ignore[typeddict-item]
    if data.get("configurationName") is not None:
        out["configuration_name"] = data["configurationName"]
    if data.get("expectedValue") is not None:
        out["expected_value"] = data["expectedValue"]
    if data.get("actualValue") is not None:
        out["actual_value"] = data["actualValue"]
    return out
