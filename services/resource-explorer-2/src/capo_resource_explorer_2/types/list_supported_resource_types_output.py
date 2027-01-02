"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ListSupportedResourceTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.resource_type_list


class ListSupportedResourceTypesOutput(TypedDict, closed=True):
    resource_types: NotRequired[
        "capo_resource_explorer_2.types.resource_type_list.ResourceTypeList"
    ]
    """<p>The list of resource types supported by Resource Explorer.</p>"""
    next_token: NotRequired["str"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>. The pagination tokens expire after 24 hours.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSupportedResourceTypesOutput:
    out: ListSupportedResourceTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceTypes") is not None:
        import capo_resource_explorer_2.types.resource_type_list

        out["resource_types"] = (
            capo_resource_explorer_2.types.resource_type_list._deserialize_json(
                data["ResourceTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
