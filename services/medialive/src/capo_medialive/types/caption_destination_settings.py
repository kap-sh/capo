"""Generated from Smithy shape ``com.amazonaws.medialive#CaptionDestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.arib_destination_settings
    import capo_medialive.types.burn_in_destination_settings
    import capo_medialive.types.dvb_sub_destination_settings
    import capo_medialive.types.ebu_tt_d_destination_settings
    import capo_medialive.types.embedded_destination_settings
    import capo_medialive.types.embedded_plus_scte20_destination_settings
    import capo_medialive.types.rtmp_caption_info_destination_settings
    import capo_medialive.types.scte20_plus_embedded_destination_settings
    import capo_medialive.types.scte27_destination_settings
    import capo_medialive.types.smpte_tt_destination_settings
    import capo_medialive.types.teletext_destination_settings
    import capo_medialive.types.ttml_destination_settings
    import capo_medialive.types.webvtt_destination_settings


class CaptionDestinationSettings(TypedDict, closed=True):
    arib_destination_settings: NotRequired[
        "capo_medialive.types.arib_destination_settings.AribDestinationSettings"
    ]
    burn_in_destination_settings: NotRequired[
        "capo_medialive.types.burn_in_destination_settings.BurnInDestinationSettings"
    ]
    dvb_sub_destination_settings: NotRequired[
        "capo_medialive.types.dvb_sub_destination_settings.DvbSubDestinationSettings"
    ]
    ebu_tt_d_destination_settings: NotRequired[
        "capo_medialive.types.ebu_tt_d_destination_settings.EbuTtDDestinationSettings"
    ]
    embedded_destination_settings: NotRequired[
        "capo_medialive.types.embedded_destination_settings.EmbeddedDestinationSettings"
    ]
    embedded_plus_scte20_destination_settings: NotRequired[
        "capo_medialive.types.embedded_plus_scte20_destination_settings.EmbeddedPlusScte20DestinationSettings"
    ]
    rtmp_caption_info_destination_settings: NotRequired[
        "capo_medialive.types.rtmp_caption_info_destination_settings.RtmpCaptionInfoDestinationSettings"
    ]
    scte20_plus_embedded_destination_settings: NotRequired[
        "capo_medialive.types.scte20_plus_embedded_destination_settings.Scte20PlusEmbeddedDestinationSettings"
    ]
    scte27_destination_settings: NotRequired[
        "capo_medialive.types.scte27_destination_settings.Scte27DestinationSettings"
    ]
    smpte_tt_destination_settings: NotRequired[
        "capo_medialive.types.smpte_tt_destination_settings.SmpteTtDestinationSettings"
    ]
    teletext_destination_settings: NotRequired[
        "capo_medialive.types.teletext_destination_settings.TeletextDestinationSettings"
    ]
    ttml_destination_settings: NotRequired[
        "capo_medialive.types.ttml_destination_settings.TtmlDestinationSettings"
    ]
    webvtt_destination_settings: NotRequired[
        "capo_medialive.types.webvtt_destination_settings.WebvttDestinationSettings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CaptionDestinationSettings) -> dict:
    out: dict = {}
    if "arib_destination_settings" in value:
        import capo_medialive.types.arib_destination_settings

        out["aribDestinationSettings"] = (
            capo_medialive.types.arib_destination_settings._serialize_json(
                value["arib_destination_settings"]
            )
        )
    if "burn_in_destination_settings" in value:
        import capo_medialive.types.burn_in_destination_settings

        out["burnInDestinationSettings"] = (
            capo_medialive.types.burn_in_destination_settings._serialize_json(
                value["burn_in_destination_settings"]
            )
        )
    if "dvb_sub_destination_settings" in value:
        import capo_medialive.types.dvb_sub_destination_settings

        out["dvbSubDestinationSettings"] = (
            capo_medialive.types.dvb_sub_destination_settings._serialize_json(
                value["dvb_sub_destination_settings"]
            )
        )
    if "ebu_tt_d_destination_settings" in value:
        import capo_medialive.types.ebu_tt_d_destination_settings

        out["ebuTtDDestinationSettings"] = (
            capo_medialive.types.ebu_tt_d_destination_settings._serialize_json(
                value["ebu_tt_d_destination_settings"]
            )
        )
    if "embedded_destination_settings" in value:
        import capo_medialive.types.embedded_destination_settings

        out["embeddedDestinationSettings"] = (
            capo_medialive.types.embedded_destination_settings._serialize_json(
                value["embedded_destination_settings"]
            )
        )
    if "embedded_plus_scte20_destination_settings" in value:
        import capo_medialive.types.embedded_plus_scte20_destination_settings

        out["embeddedPlusScte20DestinationSettings"] = (
            capo_medialive.types.embedded_plus_scte20_destination_settings._serialize_json(
                value["embedded_plus_scte20_destination_settings"]
            )
        )
    if "rtmp_caption_info_destination_settings" in value:
        import capo_medialive.types.rtmp_caption_info_destination_settings

        out["rtmpCaptionInfoDestinationSettings"] = (
            capo_medialive.types.rtmp_caption_info_destination_settings._serialize_json(
                value["rtmp_caption_info_destination_settings"]
            )
        )
    if "scte20_plus_embedded_destination_settings" in value:
        import capo_medialive.types.scte20_plus_embedded_destination_settings

        out["scte20PlusEmbeddedDestinationSettings"] = (
            capo_medialive.types.scte20_plus_embedded_destination_settings._serialize_json(
                value["scte20_plus_embedded_destination_settings"]
            )
        )
    if "scte27_destination_settings" in value:
        import capo_medialive.types.scte27_destination_settings

        out["scte27DestinationSettings"] = (
            capo_medialive.types.scte27_destination_settings._serialize_json(
                value["scte27_destination_settings"]
            )
        )
    if "smpte_tt_destination_settings" in value:
        import capo_medialive.types.smpte_tt_destination_settings

        out["smpteTtDestinationSettings"] = (
            capo_medialive.types.smpte_tt_destination_settings._serialize_json(
                value["smpte_tt_destination_settings"]
            )
        )
    if "teletext_destination_settings" in value:
        import capo_medialive.types.teletext_destination_settings

        out["teletextDestinationSettings"] = (
            capo_medialive.types.teletext_destination_settings._serialize_json(
                value["teletext_destination_settings"]
            )
        )
    if "ttml_destination_settings" in value:
        import capo_medialive.types.ttml_destination_settings

        out["ttmlDestinationSettings"] = (
            capo_medialive.types.ttml_destination_settings._serialize_json(
                value["ttml_destination_settings"]
            )
        )
    if "webvtt_destination_settings" in value:
        import capo_medialive.types.webvtt_destination_settings

        out["webvttDestinationSettings"] = (
            capo_medialive.types.webvtt_destination_settings._serialize_json(
                value["webvtt_destination_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CaptionDestinationSettings:
    out: CaptionDestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("aribDestinationSettings") is not None:
        import capo_medialive.types.arib_destination_settings

        out["arib_destination_settings"] = (
            capo_medialive.types.arib_destination_settings._deserialize_json(
                data["aribDestinationSettings"]
            )
        )
    if data.get("burnInDestinationSettings") is not None:
        import capo_medialive.types.burn_in_destination_settings

        out["burn_in_destination_settings"] = (
            capo_medialive.types.burn_in_destination_settings._deserialize_json(
                data["burnInDestinationSettings"]
            )
        )
    if data.get("dvbSubDestinationSettings") is not None:
        import capo_medialive.types.dvb_sub_destination_settings

        out["dvb_sub_destination_settings"] = (
            capo_medialive.types.dvb_sub_destination_settings._deserialize_json(
                data["dvbSubDestinationSettings"]
            )
        )
    if data.get("ebuTtDDestinationSettings") is not None:
        import capo_medialive.types.ebu_tt_d_destination_settings

        out["ebu_tt_d_destination_settings"] = (
            capo_medialive.types.ebu_tt_d_destination_settings._deserialize_json(
                data["ebuTtDDestinationSettings"]
            )
        )
    if data.get("embeddedDestinationSettings") is not None:
        import capo_medialive.types.embedded_destination_settings

        out["embedded_destination_settings"] = (
            capo_medialive.types.embedded_destination_settings._deserialize_json(
                data["embeddedDestinationSettings"]
            )
        )
    if data.get("embeddedPlusScte20DestinationSettings") is not None:
        import capo_medialive.types.embedded_plus_scte20_destination_settings

        out["embedded_plus_scte20_destination_settings"] = (
            capo_medialive.types.embedded_plus_scte20_destination_settings._deserialize_json(
                data["embeddedPlusScte20DestinationSettings"]
            )
        )
    if data.get("rtmpCaptionInfoDestinationSettings") is not None:
        import capo_medialive.types.rtmp_caption_info_destination_settings

        out["rtmp_caption_info_destination_settings"] = (
            capo_medialive.types.rtmp_caption_info_destination_settings._deserialize_json(
                data["rtmpCaptionInfoDestinationSettings"]
            )
        )
    if data.get("scte20PlusEmbeddedDestinationSettings") is not None:
        import capo_medialive.types.scte20_plus_embedded_destination_settings

        out["scte20_plus_embedded_destination_settings"] = (
            capo_medialive.types.scte20_plus_embedded_destination_settings._deserialize_json(
                data["scte20PlusEmbeddedDestinationSettings"]
            )
        )
    if data.get("scte27DestinationSettings") is not None:
        import capo_medialive.types.scte27_destination_settings

        out["scte27_destination_settings"] = (
            capo_medialive.types.scte27_destination_settings._deserialize_json(
                data["scte27DestinationSettings"]
            )
        )
    if data.get("smpteTtDestinationSettings") is not None:
        import capo_medialive.types.smpte_tt_destination_settings

        out["smpte_tt_destination_settings"] = (
            capo_medialive.types.smpte_tt_destination_settings._deserialize_json(
                data["smpteTtDestinationSettings"]
            )
        )
    if data.get("teletextDestinationSettings") is not None:
        import capo_medialive.types.teletext_destination_settings

        out["teletext_destination_settings"] = (
            capo_medialive.types.teletext_destination_settings._deserialize_json(
                data["teletextDestinationSettings"]
            )
        )
    if data.get("ttmlDestinationSettings") is not None:
        import capo_medialive.types.ttml_destination_settings

        out["ttml_destination_settings"] = (
            capo_medialive.types.ttml_destination_settings._deserialize_json(
                data["ttmlDestinationSettings"]
            )
        )
    if data.get("webvttDestinationSettings") is not None:
        import capo_medialive.types.webvtt_destination_settings

        out["webvtt_destination_settings"] = (
            capo_medialive.types.webvtt_destination_settings._deserialize_json(
                data["webvttDestinationSettings"]
            )
        )
    return out
