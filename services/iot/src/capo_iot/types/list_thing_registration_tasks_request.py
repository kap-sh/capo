"""Generated from Smithy shape ``com.amazonaws.iot#ListThingRegistrationTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.registry_max_results
    import capo_iot.types.status


class ListThingRegistrationTasksRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.</p>"""
    max_results: NotRequired["capo_iot.types.registry_max_results.RegistryMaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""
    status: NotRequired["capo_iot.types.status.Status"]
    """<p>The status of the bulk thing provisioning task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListThingRegistrationTasksRequest) -> dict:
    out: dict = {}
    return out
