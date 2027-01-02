"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchReadOperationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_read_exception
    import capo_clouddirectory.types.batch_read_successful_response


class BatchReadOperationResponse(TypedDict, closed=True):
    successful_response: NotRequired[
        "capo_clouddirectory.types.batch_read_successful_response.BatchReadSuccessfulResponse"
    ]
    """<p>Identifies which operation in a batch has succeeded.</p>"""
    exception_response: NotRequired[
        "capo_clouddirectory.types.batch_read_exception.BatchReadException"
    ]
    """<p>Identifies which operation in a batch has failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchReadOperationResponse:
    out: BatchReadOperationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfulResponse") is not None:
        import capo_clouddirectory.types.batch_read_successful_response

        out["successful_response"] = (
            capo_clouddirectory.types.batch_read_successful_response._deserialize_json(
                data["SuccessfulResponse"]
            )
        )
    if data.get("ExceptionResponse") is not None:
        import capo_clouddirectory.types.batch_read_exception

        out["exception_response"] = (
            capo_clouddirectory.types.batch_read_exception._deserialize_json(
                data["ExceptionResponse"]
            )
        )
    return out
