"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#DashBaseUrls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.dash_base_url

DashBaseUrls: TypeAlias = list["capo_mediapackagev2.types.dash_base_url.DashBaseUrl"]


# --- restJson1 ser/de ---
def _serialize_json(value: DashBaseUrls) -> list:
    import capo_mediapackagev2.types.dash_base_url

    out: list = []
    for item in value:
        out.append(capo_mediapackagev2.types.dash_base_url._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DashBaseUrls:
    import capo_mediapackagev2.types.dash_base_url

    out: DashBaseUrls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackagev2.types.dash_base_url._deserialize_json(item))
    return out
