"""Generated from Smithy shape ``com.amazonaws.notifications#StatusSummaryByRegion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.event_rule_status_summary
    import capo_notifications.types.region

StatusSummaryByRegion: TypeAlias = dict[
    "capo_notifications.types.region.Region",
    "capo_notifications.types.event_rule_status_summary.EventRuleStatusSummary",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StatusSummaryByRegion:
    out: StatusSummaryByRegion = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_notifications.types.event_rule_status_summary

        out[key] = capo_notifications.types.event_rule_status_summary._deserialize_json(
            value
        )
    return out
