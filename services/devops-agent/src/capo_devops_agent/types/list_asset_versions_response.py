"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListAssetVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_version_metadata_list
    import capo_devops_agent.types.next_token


class ListAssetVersionsResponse(TypedDict, closed=True):
    items: (
        "capo_devops_agent.types.asset_version_metadata_list.AssetVersionMetadataList"
    )
    """<p>The list of version metadata for the asset</p>"""
    next_token: NotRequired["capo_devops_agent.types.next_token.NextToken"]
    """<p>Pagination token to retrieve the next page of results. Absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetVersionsResponse:
    out: ListAssetVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_devops_agent.types.asset_version_metadata_list

        out["items"] = (
            capo_devops_agent.types.asset_version_metadata_list._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
