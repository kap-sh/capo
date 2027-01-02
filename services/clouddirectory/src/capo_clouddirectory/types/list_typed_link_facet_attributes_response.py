"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListTypedLinkFacetAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.typed_link_attribute_definition_list


class ListTypedLinkFacetAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_clouddirectory.types.typed_link_attribute_definition_list.TypedLinkAttributeDefinitionList"
    ]
    """<p>An ordered set of attributes associate with the typed link.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTypedLinkFacetAttributesResponse:
    out: ListTypedLinkFacetAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_clouddirectory.types.typed_link_attribute_definition_list

        out["attributes"] = (
            capo_clouddirectory.types.typed_link_attribute_definition_list._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
