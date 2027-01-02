"""Generated from Smithy shape ``com.amazonaws.connect#BatchPutContactResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.failed_request_list
    import capo_connect.types.successful_request_list


class BatchPutContactResponse(TypedDict, closed=True):
    successful_request_list: NotRequired[
        "capo_connect.types.successful_request_list.SuccessfulRequestList"
    ]
    """<p>List of requests for which contact was successfully created.</p>"""
    failed_request_list: NotRequired[
        "capo_connect.types.failed_request_list.FailedRequestList"
    ]
    """<p>List of requests for which contact creation failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchPutContactResponse:
    out: BatchPutContactResponse = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfulRequestList") is not None:
        import capo_connect.types.successful_request_list

        out["successful_request_list"] = (
            capo_connect.types.successful_request_list._deserialize_json(
                data["SuccessfulRequestList"]
            )
        )
    if data.get("FailedRequestList") is not None:
        import capo_connect.types.failed_request_list

        out["failed_request_list"] = (
            capo_connect.types.failed_request_list._deserialize_json(
                data["FailedRequestList"]
            )
        )
    return out
