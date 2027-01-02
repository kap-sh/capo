"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#DashEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.speke_key_provider


class DashEncryption(TypedDict, closed=True):
    speke_key_provider: NotRequired[
        "capo_mediapackage_vod.types.speke_key_provider.SpekeKeyProvider"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: DashEncryption) -> dict:
    out: dict = {}
    if "speke_key_provider" in value:
        import capo_mediapackage_vod.types.speke_key_provider

        out["spekeKeyProvider"] = (
            capo_mediapackage_vod.types.speke_key_provider._serialize_json(
                value["speke_key_provider"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DashEncryption:
    out: DashEncryption = {}  # type: ignore[typeddict-item]
    if data.get("spekeKeyProvider") is not None:
        import capo_mediapackage_vod.types.speke_key_provider

        out["speke_key_provider"] = (
            capo_mediapackage_vod.types.speke_key_provider._deserialize_json(
                data["spekeKeyProvider"]
            )
        )
    return out
