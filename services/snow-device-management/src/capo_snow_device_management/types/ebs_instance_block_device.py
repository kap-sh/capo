"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#EbsInstanceBlockDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.attachment_status


class EbsInstanceBlockDevice(TypedDict, closed=True):
    attach_time: NotRequired["datetime.datetime"]
    """<p>When the attachment was initiated.</p>"""
    delete_on_termination: NotRequired["bool"]
    """<p>A value that indicates whether the volume is deleted on instance termination.</p>"""
    status: NotRequired[
        "capo_snow_device_management.types.attachment_status.AttachmentStatus"
    ]
    """<p>The attachment state.</p>"""
    volume_id: NotRequired["str"]
    """<p>The ID of the Amazon EBS volume.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsInstanceBlockDevice:
    out: EbsInstanceBlockDevice = {}  # type: ignore[typeddict-item]
    if data.get("attachTime") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["attach_time"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["attachTime"]
            )
        )
    if data.get("deleteOnTermination") is not None:
        out["delete_on_termination"] = data["deleteOnTermination"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("volumeId") is not None:
        out["volume_id"] = data["volumeId"]
    return out
