"""Generated from Smithy shape ``com.amazonaws.securityhub#DoubleConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.double


class DoubleConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.double.Double"]
    """<p> The Security Hub CSPM default value for a control parameter that is a double. </p>"""
    min: NotRequired["capo_securityhub.types.double.Double"]
    """<p> The minimum valid value for a control parameter that is a double. </p>"""
    max: NotRequired["capo_securityhub.types.double.Double"]
    """<p> The maximum valid value for a control parameter that is a double. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DoubleConfigurationOptions:
    out: DoubleConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        out["default_value"] = float(data["DefaultValue"])
    if data.get("Min") is not None:
        out["min"] = float(data["Min"])
    if data.get("Max") is not None:
        out["max"] = float(data["Max"])
    return out
