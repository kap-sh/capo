"""Generated from Smithy shape ``com.amazonaws.ec2#SlotDateTimeRangeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.date_time


class SlotDateTimeRangeRequest(TypedDict, closed=True):
    earliest_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The earliest date and time, in UTC, for the Scheduled Instance to start.</p>"""
    latest_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The latest date and time, in UTC, for the Scheduled Instance to start. This value must be later than or equal to the earliest date and at most three months in the future.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SlotDateTimeRangeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "earliest_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time._serialize_ec2_query(
            value["earliest_time"], pairs, f"{key_prefix}EarliestTime"
        )
    if "latest_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time._serialize_ec2_query(
            value["latest_time"], pairs, f"{key_prefix}LatestTime"
        )
