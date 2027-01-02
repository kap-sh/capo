"""Generated from Smithy shape ``com.amazonaws.quicksight#NamespaceError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.namespace_error_type
    import capo_quicksight.types.string


class NamespaceError(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.namespace_error_type.NamespaceErrorType"]
    """<p>The error type.</p>"""
    message: NotRequired["capo_quicksight.types.string.String"]
    """<p>The message for the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NamespaceError:
    out: NamespaceError = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.namespace_error_type

        out["type"] = capo_quicksight.types.namespace_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
