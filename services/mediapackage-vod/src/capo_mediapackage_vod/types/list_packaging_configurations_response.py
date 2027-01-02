"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#ListPackagingConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__list_of_packaging_configuration
    import capo_mediapackage_vod.types.__string


class ListPackagingConfigurationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """A token that can be used to resume pagination from the end of the collection."""
    packaging_configurations: NotRequired[
        "capo_mediapackage_vod.types.__list_of_packaging_configuration.__listOfPackagingConfiguration"
    ]
    """A list of MediaPackage VOD PackagingConfiguration resources."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPackagingConfigurationsResponse:
    out: ListPackagingConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("packagingConfigurations") is not None:
        import capo_mediapackage_vod.types.__list_of_packaging_configuration

        out["packaging_configurations"] = (
            capo_mediapackage_vod.types.__list_of_packaging_configuration._deserialize_json(
                data["packagingConfigurations"]
            )
        )
    return out
