"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ListControlMappingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_mappings
    import capo_controlcatalog.types.pagination_token


class ListControlMappingsResponse(TypedDict, closed=True):
    control_mappings: "capo_controlcatalog.types.control_mappings.ControlMappings"
    """<p>The list of control mappings that the ListControlMappings API returns.</p>"""
    next_token: NotRequired[
        "capo_controlcatalog.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that's used to fetch the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListControlMappingsResponse:
    out: ListControlMappingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ControlMappings") is not None:
        import capo_controlcatalog.types.control_mappings

        out["control_mappings"] = (
            capo_controlcatalog.types.control_mappings._deserialize_json(
                data["ControlMappings"]
            )
        )
    else:
        out["control_mappings"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
