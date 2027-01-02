"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#MssManifest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.stream_selection


class MssManifest(TypedDict, closed=True):
    manifest_name: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """An optional string to include in the name of the manifest."""
    stream_selection: NotRequired[
        "capo_mediapackage_vod.types.stream_selection.StreamSelection"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MssManifest) -> dict:
    out: dict = {}
    if "manifest_name" in value:
        out["manifestName"] = value["manifest_name"]
    if "stream_selection" in value:
        import capo_mediapackage_vod.types.stream_selection

        out["streamSelection"] = (
            capo_mediapackage_vod.types.stream_selection._serialize_json(
                value["stream_selection"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MssManifest:
    out: MssManifest = {}  # type: ignore[typeddict-item]
    if data.get("manifestName") is not None:
        out["manifest_name"] = data["manifestName"]
    if data.get("streamSelection") is not None:
        import capo_mediapackage_vod.types.stream_selection

        out["stream_selection"] = (
            capo_mediapackage_vod.types.stream_selection._deserialize_json(
                data["streamSelection"]
            )
        )
    return out
