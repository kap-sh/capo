"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListObjectParentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.object_identifier_and_link_name_list


class BatchListObjectParentsResponse(TypedDict, closed=True):
    parent_links: NotRequired[
        "capo_clouddirectory.types.object_identifier_and_link_name_list.ObjectIdentifierAndLinkNameList"
    ]
    """<p>Returns a list of parent reference and LinkName Tuples.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListObjectParentsResponse:
    out: BatchListObjectParentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ParentLinks") is not None:
        import capo_clouddirectory.types.object_identifier_and_link_name_list

        out["parent_links"] = (
            capo_clouddirectory.types.object_identifier_and_link_name_list._deserialize_json(
                data["ParentLinks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
