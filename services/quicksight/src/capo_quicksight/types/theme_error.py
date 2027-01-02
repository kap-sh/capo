"""Generated from Smithy shape ``com.amazonaws.quicksight#ThemeError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.theme_error_type


class ThemeError(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.theme_error_type.ThemeErrorType"]
    """<p>The type of error.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThemeError:
    out: ThemeError = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.theme_error_type

        out["type"] = capo_quicksight.types.theme_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
