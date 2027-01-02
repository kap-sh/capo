"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchWriteResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_write_operation_response_list


class BatchWriteResponse(TypedDict, closed=True):
    responses: NotRequired[
        "capo_clouddirectory.types.batch_write_operation_response_list.BatchWriteOperationResponseList"
    ]
    """<p>A list of all the responses for each batch write.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchWriteResponse:
    out: BatchWriteResponse = {}  # type: ignore[typeddict-item]
    if data.get("Responses") is not None:
        import capo_clouddirectory.types.batch_write_operation_response_list

        out["responses"] = (
            capo_clouddirectory.types.batch_write_operation_response_list._deserialize_json(
                data["Responses"]
            )
        )
    return out
