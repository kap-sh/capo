"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#ListSuiteDefinitionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.max_results
    import capo_iotdeviceadvisor.types.token


class ListSuiteDefinitionsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_iotdeviceadvisor.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at once.</p>"""
    next_token: NotRequired["capo_iotdeviceadvisor.types.token.Token"]
    """<p>A token used to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSuiteDefinitionsRequest) -> dict:
    out: dict = {}
    return out
