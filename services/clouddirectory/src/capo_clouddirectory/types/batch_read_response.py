"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchReadResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_read_operation_response_list


class BatchReadResponse(TypedDict, closed=True):
    responses: NotRequired[
        "capo_clouddirectory.types.batch_read_operation_response_list.BatchReadOperationResponseList"
    ]
    """<p>A list of all the responses for each batch read.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchReadResponse:
    out: BatchReadResponse = {}  # type: ignore[typeddict-item]
    if data.get("Responses") is not None:
        import capo_clouddirectory.types.batch_read_operation_response_list

        out["responses"] = (
            capo_clouddirectory.types.batch_read_operation_response_list._deserialize_json(
                data["Responses"]
            )
        )
    return out
