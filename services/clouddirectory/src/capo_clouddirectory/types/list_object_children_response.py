"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListObjectChildrenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.link_name_to_object_identifier_map
    import capo_clouddirectory.types.next_token


class ListObjectChildrenResponse(TypedDict, closed=True):
    children: NotRequired[
        "capo_clouddirectory.types.link_name_to_object_identifier_map.LinkNameToObjectIdentifierMap"
    ]
    """<p>Children structure, which is a map with key as the <code>LinkName</code> and <code>ObjectIdentifier</code> as the value.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListObjectChildrenResponse:
    out: ListObjectChildrenResponse = {}  # type: ignore[typeddict-item]
    if data.get("Children") is not None:
        import capo_clouddirectory.types.link_name_to_object_identifier_map

        out["children"] = (
            capo_clouddirectory.types.link_name_to_object_identifier_map._deserialize_json(
                data["Children"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
