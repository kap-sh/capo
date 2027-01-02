"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#StorageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.retention_period_in_days


class StorageConfiguration(TypedDict, closed=True):
    retention_period_in_days: NotRequired[
        "capo_eventbridgev2.types.retention_period_in_days.RetentionPeriodInDays"
    ]
    """<p>Number of days events are retained on the event bus.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StorageConfiguration) -> dict:
    out: dict = {}
    if "retention_period_in_days" in value:
        out["RetentionPeriodInDays"] = value["retention_period_in_days"]
    return out
