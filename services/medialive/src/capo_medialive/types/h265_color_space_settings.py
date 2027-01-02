"""Generated from Smithy shape ``com.amazonaws.medialive#H265ColorSpaceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.color_space_passthrough_settings
    import capo_medialive.types.dolby_vision81_settings
    import capo_medialive.types.dolby_vision84_settings
    import capo_medialive.types.hdr10_settings
    import capo_medialive.types.hlg2020_settings
    import capo_medialive.types.rec601_settings
    import capo_medialive.types.rec709_settings


class H265ColorSpaceSettings(TypedDict, closed=True):
    color_space_passthrough_settings: NotRequired[
        "capo_medialive.types.color_space_passthrough_settings.ColorSpacePassthroughSettings"
    ]
    dolby_vision81_settings: NotRequired[
        "capo_medialive.types.dolby_vision81_settings.DolbyVision81Settings"
    ]
    hdr10_settings: NotRequired["capo_medialive.types.hdr10_settings.Hdr10Settings"]
    rec601_settings: NotRequired["capo_medialive.types.rec601_settings.Rec601Settings"]
    rec709_settings: NotRequired["capo_medialive.types.rec709_settings.Rec709Settings"]
    hlg2020_settings: NotRequired[
        "capo_medialive.types.hlg2020_settings.Hlg2020Settings"
    ]
    dolby_vision84_settings: NotRequired[
        "capo_medialive.types.dolby_vision84_settings.DolbyVision84Settings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: H265ColorSpaceSettings) -> dict:
    out: dict = {}
    if "color_space_passthrough_settings" in value:
        import capo_medialive.types.color_space_passthrough_settings

        out["colorSpacePassthroughSettings"] = (
            capo_medialive.types.color_space_passthrough_settings._serialize_json(
                value["color_space_passthrough_settings"]
            )
        )
    if "dolby_vision81_settings" in value:
        import capo_medialive.types.dolby_vision81_settings

        out["dolbyVision81Settings"] = (
            capo_medialive.types.dolby_vision81_settings._serialize_json(
                value["dolby_vision81_settings"]
            )
        )
    if "hdr10_settings" in value:
        import capo_medialive.types.hdr10_settings

        out["hdr10Settings"] = capo_medialive.types.hdr10_settings._serialize_json(
            value["hdr10_settings"]
        )
    if "rec601_settings" in value:
        import capo_medialive.types.rec601_settings

        out["rec601Settings"] = capo_medialive.types.rec601_settings._serialize_json(
            value["rec601_settings"]
        )
    if "rec709_settings" in value:
        import capo_medialive.types.rec709_settings

        out["rec709Settings"] = capo_medialive.types.rec709_settings._serialize_json(
            value["rec709_settings"]
        )
    if "hlg2020_settings" in value:
        import capo_medialive.types.hlg2020_settings

        out["hlg2020Settings"] = capo_medialive.types.hlg2020_settings._serialize_json(
            value["hlg2020_settings"]
        )
    if "dolby_vision84_settings" in value:
        import capo_medialive.types.dolby_vision84_settings

        out["dolbyVision84Settings"] = (
            capo_medialive.types.dolby_vision84_settings._serialize_json(
                value["dolby_vision84_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> H265ColorSpaceSettings:
    out: H265ColorSpaceSettings = {}  # type: ignore[typeddict-item]
    if data.get("colorSpacePassthroughSettings") is not None:
        import capo_medialive.types.color_space_passthrough_settings

        out["color_space_passthrough_settings"] = (
            capo_medialive.types.color_space_passthrough_settings._deserialize_json(
                data["colorSpacePassthroughSettings"]
            )
        )
    if data.get("dolbyVision81Settings") is not None:
        import capo_medialive.types.dolby_vision81_settings

        out["dolby_vision81_settings"] = (
            capo_medialive.types.dolby_vision81_settings._deserialize_json(
                data["dolbyVision81Settings"]
            )
        )
    if data.get("hdr10Settings") is not None:
        import capo_medialive.types.hdr10_settings

        out["hdr10_settings"] = capo_medialive.types.hdr10_settings._deserialize_json(
            data["hdr10Settings"]
        )
    if data.get("rec601Settings") is not None:
        import capo_medialive.types.rec601_settings

        out["rec601_settings"] = capo_medialive.types.rec601_settings._deserialize_json(
            data["rec601Settings"]
        )
    if data.get("rec709Settings") is not None:
        import capo_medialive.types.rec709_settings

        out["rec709_settings"] = capo_medialive.types.rec709_settings._deserialize_json(
            data["rec709Settings"]
        )
    if data.get("hlg2020Settings") is not None:
        import capo_medialive.types.hlg2020_settings

        out["hlg2020_settings"] = (
            capo_medialive.types.hlg2020_settings._deserialize_json(
                data["hlg2020Settings"]
            )
        )
    if data.get("dolbyVision84Settings") is not None:
        import capo_medialive.types.dolby_vision84_settings

        out["dolby_vision84_settings"] = (
            capo_medialive.types.dolby_vision84_settings._deserialize_json(
                data["dolbyVision84Settings"]
            )
        )
    return out
