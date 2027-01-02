"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListViewsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.view_arn_list


class ListViewsOutput(TypedDict, closed=True):
    views: NotRequired["capo_resource_explorer_2.types.view_arn_list.ViewArnList"]
    """<p>The list of views available in the Amazon Web Services Region in which you called this operation.</p>"""
    next_token: NotRequired["str"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. The pagination tokens expire after 24 hours.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListViewsOutput:
    out: ListViewsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Views") is not None:
        import capo_resource_explorer_2.types.view_arn_list

        out["views"] = capo_resource_explorer_2.types.view_arn_list._deserialize_json(
            data["Views"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
