"""Generated from Smithy shape ``com.amazonaws.medialive#MediaConnectRouterContainerSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.m2ts_settings


class MediaConnectRouterContainerSettings(TypedDict, closed=True):
    m2ts_settings: NotRequired["capo_medialive.types.m2ts_settings.M2tsSettings"]


# --- restJson1 ser/de ---
def _serialize_json(value: MediaConnectRouterContainerSettings) -> dict:
    out: dict = {}
    if "m2ts_settings" in value:
        import capo_medialive.types.m2ts_settings

        out["m2tsSettings"] = capo_medialive.types.m2ts_settings._serialize_json(
            value["m2ts_settings"]
        )
    return out


def _deserialize_json(data: dict) -> MediaConnectRouterContainerSettings:
    out: MediaConnectRouterContainerSettings = {}  # type: ignore[typeddict-item]
    if data.get("m2tsSettings") is not None:
        import capo_medialive.types.m2ts_settings

        out["m2ts_settings"] = capo_medialive.types.m2ts_settings._deserialize_json(
            data["m2tsSettings"]
        )
    return out
