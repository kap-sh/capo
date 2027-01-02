"""Generated from Smithy shape ``com.amazonaws.connect#ListInstanceAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attributes_list
    import capo_connect.types.next_token


class ListInstanceAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_connect.types.attributes_list.AttributesList"]
    """<p>The attribute types.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInstanceAttributesResponse:
    out: ListInstanceAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_connect.types.attributes_list

        out["attributes"] = capo_connect.types.attributes_list._deserialize_json(
            data["Attributes"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
