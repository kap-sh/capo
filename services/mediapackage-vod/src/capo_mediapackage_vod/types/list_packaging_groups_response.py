"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#ListPackagingGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__list_of_packaging_group
    import capo_mediapackage_vod.types.__string


class ListPackagingGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """A token that can be used to resume pagination from the end of the collection."""
    packaging_groups: NotRequired[
        "capo_mediapackage_vod.types.__list_of_packaging_group.__listOfPackagingGroup"
    ]
    """A list of MediaPackage VOD PackagingGroup resources."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPackagingGroupsResponse:
    out: ListPackagingGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("packagingGroups") is not None:
        import capo_mediapackage_vod.types.__list_of_packaging_group

        out["packaging_groups"] = (
            capo_mediapackage_vod.types.__list_of_packaging_group._deserialize_json(
                data["packagingGroups"]
            )
        )
    return out
