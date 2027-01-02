"""Generated from Smithy shape ``com.amazonaws.eks#ListAddonsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string
    import capo_eks.types.string_list


class ListAddonsResponse(TypedDict, closed=True):
    addons: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>A list of installed add-ons.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListAddons</code> request. When the results of a <code>ListAddons</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAddonsResponse:
    out: ListAddonsResponse = {}  # type: ignore[typeddict-item]
    if data.get("addons") is not None:
        import capo_eks.types.string_list

        out["addons"] = capo_eks.types.string_list._deserialize_json(data["addons"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
