"""Generated from Smithy shape ``com.amazonaws.iot#ListOTAUpdatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.ota_updates_summary


class ListOTAUpdatesResponse(TypedDict, closed=True):
    ota_updates: NotRequired["capo_iot.types.ota_updates_summary.OTAUpdatesSummary"]
    """<p>A list of OTA update jobs.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token to use to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOTAUpdatesResponse:
    out: ListOTAUpdatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("otaUpdates") is not None:
        import capo_iot.types.ota_updates_summary

        out["ota_updates"] = capo_iot.types.ota_updates_summary._deserialize_json(
            data["otaUpdates"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
