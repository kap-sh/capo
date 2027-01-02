"""Generated from Smithy shape ``com.amazonaws.wickr#BatchResetDevicesForUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.batch_device_error_response_items
    import capo_wickr.types.batch_device_success_response_items
    import capo_wickr.types.generic_string


class BatchResetDevicesForUserResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the overall result of the batch device reset operation.</p>"""
    successful: NotRequired[
        "capo_wickr.types.batch_device_success_response_items.BatchDeviceSuccessResponseItems"
    ]
    """<p>A list of application IDs that were successfully reset.</p>"""
    failed: NotRequired[
        "capo_wickr.types.batch_device_error_response_items.BatchDeviceErrorResponseItems"
    ]
    """<p>A list of device reset attempts that failed, including error details explaining why each device could not be reset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchResetDevicesForUserResponse:
    out: BatchResetDevicesForUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("successful") is not None:
        import capo_wickr.types.batch_device_success_response_items

        out["successful"] = (
            capo_wickr.types.batch_device_success_response_items._deserialize_json(
                data["successful"]
            )
        )
    if data.get("failed") is not None:
        import capo_wickr.types.batch_device_error_response_items

        out["failed"] = (
            capo_wickr.types.batch_device_error_response_items._deserialize_json(
                data["failed"]
            )
        )
    return out
