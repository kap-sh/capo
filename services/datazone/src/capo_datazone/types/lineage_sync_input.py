"""Generated from Smithy shape ``com.amazonaws.datazone#LineageSyncInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.lineage_sync_schedule_cron_string
    import capo_datazone.types.timezone


class LineageSyncInput(TypedDict, closed=True):
    timezone: NotRequired["capo_datazone.types.timezone.Timezone"]
    """<p>The timezone of the lineage sync schedule.</p>"""
    enabled: "bool"
    """<p>Specifies whether lineage sync is enabled.</p>"""
    schedule: NotRequired[
        "capo_datazone.types.lineage_sync_schedule_cron_string.LineageSyncScheduleCronString"
    ]
    """<p>The schedule of the lineage sync.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LineageSyncInput) -> dict:
    out: dict = {}
    if "timezone" in value:
        import capo_datazone.types.timezone

        out["timezone"] = capo_datazone.types.timezone._serialize_json(
            value["timezone"]
        )
    out["enabled"] = value["enabled"]
    if "schedule" in value:
        out["schedule"] = value["schedule"]
    return out
