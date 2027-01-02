"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListNotificationConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.max_results
    import capo_iot_managed_integrations.types.next_token


class ListNotificationConfigurationsRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_iot_managed_integrations.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return at one time.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNotificationConfigurationsRequest) -> dict:
    out: dict = {}
    return out
