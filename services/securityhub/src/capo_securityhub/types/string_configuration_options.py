"""Generated from Smithy shape ``com.amazonaws.securityhub#StringConfigurationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class StringConfigurationOptions(TypedDict, closed=True):
    default_value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The Security Hub CSPM default value for a control parameter that is a string. </p>"""
    re2_expression: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> An RE2 regular expression that Security Hub CSPM uses to validate a user-provided control parameter string. </p>"""
    expression_description: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The description of the RE2 regular expression. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringConfigurationOptions:
    out: StringConfigurationOptions = {}  # type: ignore[typeddict-item]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("Re2Expression") is not None:
        out["re2_expression"] = data["Re2Expression"]
    if data.get("ExpressionDescription") is not None:
        out["expression_description"] = data["ExpressionDescription"]
    return out
