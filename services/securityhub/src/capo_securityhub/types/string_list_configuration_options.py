"""Generated from Smithy shape ``com.amazonaws.securityhub#StringListConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class StringListConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p> The Security Hub CSPM default value for a control parameter that is a list of strings. </p>"""
    re2_expression: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> An RE2 regular expression that Security Hub CSPM uses to validate a user-provided list of strings for a control parameter. </p>"""
    max_items: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum number of list items that a string list control parameter can accept. </p>"""
    expression_description: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The description of the RE2 regular expression. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringListConfigurationOptions:
    out: StringListConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        import capo_securityhub.types.string_list

        out["default_value"] = capo_securityhub.types.string_list._deserialize_json(
            data["DefaultValue"]
        )
    if data.get("Re2Expression") is not None:
        out["re2_expression"] = data["Re2Expression"]
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    if data.get("ExpressionDescription") is not None:
        out["expression_description"] = data["ExpressionDescription"]
    return out
