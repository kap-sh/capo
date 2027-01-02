"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.flywheel_status
    import capo_comprehend.types.timestamp


class FlywheelFilter(TypedDict, closed=True):
    status: NotRequired["capo_comprehend.types.flywheel_status.FlywheelStatus"]
    """<p>Filter the flywheels based on the flywheel status.</p>"""
    creation_time_after: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filter the flywheels to include flywheels created after the specified time.</p>"""
    creation_time_before: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filter the flywheels to include flywheels created before the specified time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FlywheelFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_comprehend.types.flywheel_status

        out["Status"] = capo_comprehend.types.flywheel_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "creation_time_after" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeAfter"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeBefore"] = (
            capo_comprehend.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FlywheelFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_comprehend.types.flywheel_status

        out["Status"] = capo_comprehend.types.flywheel_status._serialize_cbor(
            value["status"]
        )
    if "creation_time_after" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeAfter"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["creation_time_after"]
        )
    if "creation_time_before" in value:
        import capo_comprehend.types.timestamp

        out["CreationTimeBefore"] = capo_comprehend.types.timestamp._serialize_cbor(
            value["creation_time_before"]
        )
    return out
