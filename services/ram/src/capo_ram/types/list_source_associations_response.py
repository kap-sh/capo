"""Generated from Smithy shape ``com.amazonaws.ram#ListSourceAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.associated_source_list
    import capo_ram.types.string


class ListSourceAssociationsResponse(TypedDict, closed=True):
    source_associations: NotRequired[
        "capo_ram.types.associated_source_list.AssociatedSourceList"
    ]
    """<p>Information about the source associations.</p>"""
    next_token: NotRequired["capo_ram.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSourceAssociationsResponse:
    out: ListSourceAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceAssociations") is not None:
        import capo_ram.types.associated_source_list

        out["source_associations"] = (
            capo_ram.types.associated_source_list._deserialize_json(
                data["sourceAssociations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
