"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#StorageConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.retention_period_in_days
    import capo_eventbridgev2.types.timestamp


class StorageConfigurationOutput(TypedDict, closed=True):
    retention_period_in_days: NotRequired[
        "capo_eventbridgev2.types.retention_period_in_days.RetentionPeriodInDays"
    ]
    """<p>Number of days events are retained on the event bus.</p>"""
    retention_window_start_time: NotRequired[
        "capo_eventbridgev2.types.timestamp.Timestamp"
    ]
    """<p>The earliest point in time from which stored events are available. Events older than this have expired from retention.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StorageConfigurationOutput:
    out: StorageConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RetentionPeriodInDays") is not None:
        out["retention_period_in_days"] = data["RetentionPeriodInDays"]
    if data.get("RetentionWindowStartTime") is not None:
        import capo_eventbridgev2.types.timestamp

        out["retention_window_start_time"] = (
            capo_eventbridgev2.types.timestamp._deserialize_cbor(
                data["RetentionWindowStartTime"]
            )
        )
    return out
