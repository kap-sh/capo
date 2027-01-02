"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListAssociationsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.associations_list
    import capo_devops_agent.types.next_token


class ListAssociationsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_devops_agent.types.next_token.NextToken"]
    """<p>Token to retrieve the next page of results, if there are more results.</p>"""
    associations: "capo_devops_agent.types.associations_list.AssociationsList"
    """<p>The list of associations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociationsOutput:
    out: ListAssociationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("associations") is not None:
        import capo_devops_agent.types.associations_list

        out["associations"] = (
            capo_devops_agent.types.associations_list._deserialize_json(
                data["associations"]
            )
        )
    else:
        out["associations"] = []
    return out


def _redact_sensitive(value: ListAssociationsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "associations" in value:
        import capo_devops_agent.types.associations_list

        out["associations"] = (
            capo_devops_agent.types.associations_list._redact_sensitive(
                value["associations"]
            )
        )
    return out
