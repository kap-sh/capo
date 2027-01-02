"""Generated from Smithy shape ``com.amazonaws.greengrassv2#BatchAssociateClientDeviceWithCoreDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.associate_client_device_with_core_device_error_list


class BatchAssociateClientDeviceWithCoreDeviceResponse(TypedDict, closed=True):
    error_entries: NotRequired[
        "capo_greengrassv2.types.associate_client_device_with_core_device_error_list.AssociateClientDeviceWithCoreDeviceErrorList"
    ]
    """<p>The list of any errors for the entries in the request. Each error entry contains the name of the IoT thing that failed to associate.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAssociateClientDeviceWithCoreDeviceResponse:
    out: BatchAssociateClientDeviceWithCoreDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("errorEntries") is not None:
        import capo_greengrassv2.types.associate_client_device_with_core_device_error_list

        out["error_entries"] = (
            capo_greengrassv2.types.associate_client_device_with_core_device_error_list._deserialize_json(
                data["errorEntries"]
            )
        )
    return out
