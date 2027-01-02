"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListPublisherAssociationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.publisher_association_list


class ListPublisherAssociationsResponse(TypedDict, closed=True):
    items: "capo_agent_registry_control.types.publisher_association_list.PublisherAssociationList"
    """<p>The publisher associations on this page of results.</p>"""
    next_token: NotRequired["capo_agent_registry_control.types.next_token.NextToken"]
    """<p>The token to use to get the next page of results. Absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPublisherAssociationsResponse:
    out: ListPublisherAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_agent_registry_control.types.publisher_association_list

        out["items"] = (
            capo_agent_registry_control.types.publisher_association_list._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListPublisherAssociationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_agent_registry_control.types.publisher_association_list

        out["items"] = (
            capo_agent_registry_control.types.publisher_association_list._redact_sensitive(
                value["items"]
            )
        )
    return out
