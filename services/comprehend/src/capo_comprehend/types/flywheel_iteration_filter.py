"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelIterationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.timestamp


class FlywheelIterationFilter(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filter the flywheel iterations to include iterations created after the specified time.</p>"""
    creation_time_before: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Filter the flywheel iterations to include iterations created before the specified time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FlywheelIterationFilter) -> dict:
    out: dict = {}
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
def _serialize_cbor(value: FlywheelIterationFilter) -> dict:
    out: dict = {}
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
