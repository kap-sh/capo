"""Generated from Smithy shape ``com.amazonaws.iot#ListOTAUpdatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.max_results
    import capo_iot.types.next_token
    import capo_iot.types.ota_update_status


class ListOTAUpdatesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_iot.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token used to retrieve the next set of results.</p>"""
    ota_update_status: NotRequired["capo_iot.types.ota_update_status.OTAUpdateStatus"]
    """<p>The OTA update job status.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListOTAUpdatesRequest) -> dict:
    out: dict = {}
    return out
