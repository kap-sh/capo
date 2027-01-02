"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListEventIntegrationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.event_integration_associations_list
    import capo_appintegrations.types.next_token


class ListEventIntegrationAssociationsResponse(TypedDict, closed=True):
    event_integration_associations: NotRequired[
        "capo_appintegrations.types.event_integration_associations_list.EventIntegrationAssociationsList"
    ]
    """<p>The event integration associations.</p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventIntegrationAssociationsResponse:
    out: ListEventIntegrationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrationAssociations") is not None:
        import capo_appintegrations.types.event_integration_associations_list

        out["event_integration_associations"] = (
            capo_appintegrations.types.event_integration_associations_list._deserialize_json(
                data["EventIntegrationAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
