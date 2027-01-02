"""Generated from Smithy shape ``com.amazonaws.securityhub#IntegerConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class IntegerConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The Security Hub CSPM default value for a control parameter that is an integer. </p>"""
    min: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The minimum valid value for a control parameter that is an integer. </p>"""
    max: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum valid value for a control parameter that is an integer. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntegerConfigurationOptions:
    out: IntegerConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("Min") is not None:
        out["min"] = data["Min"]
    if data.get("Max") is not None:
        out["max"] = data["Max"]
    return out
