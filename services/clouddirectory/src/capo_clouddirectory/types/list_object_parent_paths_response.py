"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListObjectParentPathsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.path_to_object_identifiers_list


class ListObjectParentPathsResponse(TypedDict, closed=True):
    path_to_object_identifiers_list: NotRequired[
        "capo_clouddirectory.types.path_to_object_identifiers_list.PathToObjectIdentifiersList"
    ]
    """<p>Returns the path to the <code>ObjectIdentifiers</code> that are associated with the directory.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListObjectParentPathsResponse:
    out: ListObjectParentPathsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PathToObjectIdentifiersList") is not None:
        import capo_clouddirectory.types.path_to_object_identifiers_list

        out["path_to_object_identifiers_list"] = (
            capo_clouddirectory.types.path_to_object_identifiers_list._deserialize_json(
                data["PathToObjectIdentifiersList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
