"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListFacetAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.facet_attribute_list
    import capo_clouddirectory.types.next_token


class ListFacetAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_clouddirectory.types.facet_attribute_list.FacetAttributeList"
    ]
    """<p>The attributes attached to the facet.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFacetAttributesResponse:
    out: ListFacetAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_clouddirectory.types.facet_attribute_list

        out["attributes"] = (
            capo_clouddirectory.types.facet_attribute_list._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
