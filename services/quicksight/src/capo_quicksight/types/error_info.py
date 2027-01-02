"""Generated from Smithy shape ``com.amazonaws.quicksight#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.ingestion_error_type
    import capo_quicksight.types.string


class ErrorInfo(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.ingestion_error_type.IngestionErrorType"]
    """<p>Error type.</p>"""
    message: NotRequired["capo_quicksight.types.string.String"]
    """<p>Error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.ingestion_error_type

        out["type"] = capo_quicksight.types.ingestion_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
