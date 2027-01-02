"""Generated from Smithy shape ``com.amazonaws.fis#ListTargetResourceTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.next_token
    import capo_fis.types.target_resource_type_summary_list


class ListTargetResourceTypesResponse(TypedDict, closed=True):
    target_resource_types: NotRequired[
        "capo_fis.types.target_resource_type_summary_list.TargetResourceTypeSummaryList"
    ]
    """<p>The target resource types.</p>"""
    next_token: NotRequired["capo_fis.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTargetResourceTypesResponse:
    out: ListTargetResourceTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetResourceTypes") is not None:
        import capo_fis.types.target_resource_type_summary_list

        out["target_resource_types"] = (
            capo_fis.types.target_resource_type_summary_list._deserialize_json(
                data["targetResourceTypes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
