"""Generated from Smithy shape ``com.amazonaws.securityhub#BooleanConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean


class BooleanConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> The Security Hub CSPM default value for a boolean parameter. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BooleanConfigurationOptions:
    out: BooleanConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    return out
