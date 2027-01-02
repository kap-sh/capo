"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ResolveComponentCandidatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.resolved_component_versions_list


class ResolveComponentCandidatesResponse(TypedDict, closed=True):
    resolved_component_versions: NotRequired[
        "capo_greengrassv2.types.resolved_component_versions_list.ResolvedComponentVersionsList"
    ]
    """<p>A list of components that meet the requirements that you specify in the request. This list includes each component's recipe that you can use to install the component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResolveComponentCandidatesResponse:
    out: ResolveComponentCandidatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("resolvedComponentVersions") is not None:
        import capo_greengrassv2.types.resolved_component_versions_list

        out["resolved_component_versions"] = (
            capo_greengrassv2.types.resolved_component_versions_list._deserialize_json(
                data["resolvedComponentVersions"]
            )
        )
    return out
