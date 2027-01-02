"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListEventIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.event_integrations_list
    import capo_appintegrations.types.next_token


class ListEventIntegrationsResponse(TypedDict, closed=True):
    event_integrations: NotRequired[
        "capo_appintegrations.types.event_integrations_list.EventIntegrationsList"
    ]
    """<p>The event integrations.</p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventIntegrationsResponse:
    out: ListEventIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrations") is not None:
        import capo_appintegrations.types.event_integrations_list

        out["event_integrations"] = (
            capo_appintegrations.types.event_integrations_list._deserialize_json(
                data["EventIntegrations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
