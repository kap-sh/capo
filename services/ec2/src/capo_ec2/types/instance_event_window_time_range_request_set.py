"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceEventWindowTimeRangeRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_event_window_time_range_request

InstanceEventWindowTimeRangeRequestSet: TypeAlias = list[
    "capo_ec2.types.instance_event_window_time_range_request.InstanceEventWindowTimeRangeRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceEventWindowTimeRangeRequestSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_event_window_time_range_request

        capo_ec2.types.instance_event_window_time_range_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
