"""Generated from Smithy shape ``com.amazonaws.apiportal#FailedManagedApiItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.failed_item_error_code
    import capo_apiportal.types.managed_api_id


class FailedManagedApiItem(TypedDict, closed=True):
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The identifier of the Managed API that could not be processed."""
    error_code: "capo_apiportal.types.failed_item_error_code.FailedItemErrorCode"
    error_message: "str"
    """A description of the failure."""


# --- restJson1 ser/de ---
def serialize_json(value: FailedManagedApiItem) -> dict:
    out: dict = {}
    out["managedApiId"] = value["managed_api_id"]
    import capo_apiportal.types.failed_item_error_code

    out["errorCode"] = capo_apiportal.types.failed_item_error_code.serialize_json(
        value["error_code"]
    )
    out["errorMessage"] = value["error_message"]
    return out


def deserialize_json(data: dict) -> FailedManagedApiItem:
    out: FailedManagedApiItem = {}  # type: ignore[typeddict-item]
    if data.get("managedApiId") is not None:
        out["managed_api_id"] = data["managedApiId"]
    else:
        out["managed_api_id"] = ""
    if data.get("errorCode") is not None:
        import capo_apiportal.types.failed_item_error_code

        out["error_code"] = (
            capo_apiportal.types.failed_item_error_code.deserialize_json(
                data["errorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_apiportal.types.failed_item_error_code.FailedItemErrorCode", ""
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    else:
        out["error_message"] = ""
    return out
