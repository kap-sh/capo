"""Generated from Smithy shape ``com.amazonaws.securityhub#EnumListConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.string_list


class EnumListConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p> The Security Hub CSPM default value for a control parameter that is a list of enums. </p>"""
    max_items: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum number of list items that an enum list control parameter can accept. </p>"""
    allowed_values: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p> The valid values for a control parameter that is a list of enums. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnumListConfigurationOptions:
    out: EnumListConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        import capo_securityhub.types.string_list

        out["default_value"] = capo_securityhub.types.string_list._deserialize_json(
            data["DefaultValue"]
        )
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    if data.get("AllowedValues") is not None:
        import capo_securityhub.types.string_list

        out["allowed_values"] = capo_securityhub.types.string_list._deserialize_json(
            data["AllowedValues"]
        )
    return out
