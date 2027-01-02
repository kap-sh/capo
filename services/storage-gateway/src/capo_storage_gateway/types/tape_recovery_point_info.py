"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeRecoveryPointInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_arn
    import capo_storage_gateway.types.tape_recovery_point_status
    import capo_storage_gateway.types.tape_size
    import capo_storage_gateway.types.time


class TapeRecoveryPointInfo(TypedDict, closed=True):
    tape_arn: NotRequired["capo_storage_gateway.types.tape_arn.TapeARN"]
    """<p>The Amazon Resource Name (ARN) of the virtual tape.</p>"""
    tape_recovery_point_time: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time when the point-in-time view of the virtual tape was replicated for later recovery.</p> <p>The default timestamp format of the tape recovery point time is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format.</p>"""
    tape_size_in_bytes: NotRequired["capo_storage_gateway.types.tape_size.TapeSize"]
    """<p>The size, in bytes, of the virtual tapes to recover.</p>"""
    tape_status: NotRequired[
        "capo_storage_gateway.types.tape_recovery_point_status.TapeRecoveryPointStatus"
    ]
    """<p>The status of the virtual tapes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TapeRecoveryPointInfo:
    out: TapeRecoveryPointInfo = {}  # type: ignore[typeddict-item]
    if data.get("TapeARN") is not None:
        out["tape_arn"] = data["TapeARN"]
    if data.get("TapeRecoveryPointTime") is not None:
        import capo_storage_gateway.types.time

        out["tape_recovery_point_time"] = (
            capo_storage_gateway.types.time._deserialize_aws_json_1_1(
                data["TapeRecoveryPointTime"]
            )
        )
    if data.get("TapeSizeInBytes") is not None:
        out["tape_size_in_bytes"] = data["TapeSizeInBytes"]
    if data.get("TapeStatus") is not None:
        out["tape_status"] = data["TapeStatus"]
    return out
