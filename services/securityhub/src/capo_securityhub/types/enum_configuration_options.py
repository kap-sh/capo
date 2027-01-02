"""Generated from Smithy shape ``com.amazonaws.securityhub#EnumConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class EnumConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Security Hub CSPM default value for a control parameter that is an enum. </p>"""
    allowed_values: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p> The valid values for a control parameter that is an enum. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnumConfigurationOptions:
    out: EnumConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("AllowedValues") is not None:
        import capo_securityhub.types.string_list

        out["allowed_values"] = capo_securityhub.types.string_list._deserialize_json(
            data["AllowedValues"]
        )
    return out
