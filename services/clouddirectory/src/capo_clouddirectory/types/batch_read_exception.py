"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchReadException``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_read_exception_type
    import capo_clouddirectory.types.exception_message


class BatchReadException(TypedDict, closed=True):
    type: NotRequired[
        "capo_clouddirectory.types.batch_read_exception_type.BatchReadExceptionType"
    ]
    """<p>A type of exception, such as <code>InvalidArnException</code>.</p>"""
    message: NotRequired["capo_clouddirectory.types.exception_message.ExceptionMessage"]
    """<p>An exception message that is associated with the failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchReadException:
    out: BatchReadException = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_clouddirectory.types.batch_read_exception_type

        out["type"] = (
            capo_clouddirectory.types.batch_read_exception_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
