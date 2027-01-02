"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.resource_list


class ListResourcesOutput(TypedDict, closed=True):
    resources: NotRequired["capo_resource_explorer_2.types.resource_list.ResourceList"]
    """<p>The list of structures that describe the resources that match the query. </p>"""
    next_token: NotRequired["str"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. The pagination tokens expire after 24 hours.</p>"""
    view_arn: NotRequired["str"]
    """<p>The Amazon resource name (ARN) of the view that this operation used to perform the search. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcesOutput:
    out: ListResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Resources") is not None:
        import capo_resource_explorer_2.types.resource_list

        out["resources"] = (
            capo_resource_explorer_2.types.resource_list._deserialize_json(
                data["Resources"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ViewArn") is not None:
        out["view_arn"] = data["ViewArn"]
    return out
