"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorTransferState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.creation_time
    import capo_fsx.types.snapmirror_transfer_bytes
    import capo_fsx.types.snapmirror_transfer_duration
    import capo_fsx.types.snapmirror_transfer_status
    import capo_fsx.types.snapmirror_transfer_type


class SnapmirrorTransferState(TypedDict, closed=True):
    state: NotRequired[
        "capo_fsx.types.snapmirror_transfer_status.SnapmirrorTransferStatus"
    ]
    """<p>The state of the transfer that ONTAP reports.</p>"""
    type: NotRequired["capo_fsx.types.snapmirror_transfer_type.SnapmirrorTransferType"]
    """<p>The type of the transfer that ONTAP reports.</p>"""
    bytes_transferred: NotRequired[
        "capo_fsx.types.snapmirror_transfer_bytes.SnapmirrorTransferBytes"
    ]
    """<p>The number of bytes that the transfer transferred.</p>"""
    duration: NotRequired[
        "capo_fsx.types.snapmirror_transfer_duration.SnapmirrorTransferDuration"
    ]
    """<p>The duration of the transfer, in ISO 8601 duration format.</p>"""
    end_time: NotRequired["capo_fsx.types.creation_time.CreationTime"]
    """<p>The time that the transfer ended.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorTransferState) -> dict:
    out: dict = {}
    if "state" in value:
        out["State"] = value["state"]
    if "type" in value:
        out["Type"] = value["type"]
    if "bytes_transferred" in value:
        out["BytesTransferred"] = value["bytes_transferred"]
    if "duration" in value:
        out["Duration"] = value["duration"]
    if "end_time" in value:
        import capo_fsx.types.creation_time

        out["EndTime"] = capo_fsx.types.creation_time.serialize_aws_json_1_1(
            value["end_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorTransferState:
    out: SnapmirrorTransferState = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("BytesTransferred") is not None:
        out["bytes_transferred"] = data["BytesTransferred"]
    if data.get("Duration") is not None:
        out["duration"] = data["Duration"]
    if data.get("EndTime") is not None:
        import capo_fsx.types.creation_time

        out["end_time"] = capo_fsx.types.creation_time.deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
