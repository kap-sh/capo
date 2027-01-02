"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.resource_info_list
    import capo_lakeformation.types.token


class ListResourcesResponse(TypedDict, closed=True):
    resource_info_list: NotRequired[
        "capo_lakeformation.types.resource_info_list.ResourceInfoList"
    ]
    """<p>A summary of the data lake resources.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, if this is not the first call to retrieve these resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourcesResponse:
    out: ListResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceInfoList") is not None:
        import capo_lakeformation.types.resource_info_list

        out["resource_info_list"] = (
            capo_lakeformation.types.resource_info_list._deserialize_json(
                data["ResourceInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
