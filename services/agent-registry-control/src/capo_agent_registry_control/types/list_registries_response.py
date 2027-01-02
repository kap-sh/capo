"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListRegistriesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.registry_summary_list


class ListRegistriesResponse(TypedDict, closed=True):
    registries: (
        "capo_agent_registry_control.types.registry_summary_list.RegistrySummaryList"
    )
    """<p>List of registry summaries</p>"""
    next_token: NotRequired["capo_agent_registry_control.types.next_token.NextToken"]
    """<p>Token for next page of results</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRegistriesResponse:
    out: ListRegistriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("registries") is not None:
        import capo_agent_registry_control.types.registry_summary_list

        out["registries"] = (
            capo_agent_registry_control.types.registry_summary_list._deserialize_json(
                data["registries"]
            )
        )
    else:
        out["registries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListRegistriesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "registries" in value:
        import capo_agent_registry_control.types.registry_summary_list

        out["registries"] = (
            capo_agent_registry_control.types.registry_summary_list._redact_sensitive(
                value["registries"]
            )
        )
    return out
