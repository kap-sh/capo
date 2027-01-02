"""Generated from Smithy shape ``com.amazonaws.proton#GetServiceSyncBlockerSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.service_sync_blocker_summary


class GetServiceSyncBlockerSummaryOutput(TypedDict, closed=True):
    service_sync_blocker_summary: NotRequired[
        "capo_proton.types.service_sync_blocker_summary.ServiceSyncBlockerSummary"
    ]
    """<p>The detailed data of the requested service sync blocker summary.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetServiceSyncBlockerSummaryOutput:
    out: GetServiceSyncBlockerSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("serviceSyncBlockerSummary") is not None:
        import capo_proton.types.service_sync_blocker_summary

        out["service_sync_blocker_summary"] = (
            capo_proton.types.service_sync_blocker_summary._deserialize_aws_json_1_0(
                data["serviceSyncBlockerSummary"]
            )
        )
    return out
