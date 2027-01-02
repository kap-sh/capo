"""Generated from Smithy shape ``com.amazonaws.medialive#HlsCdnSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.hls_akamai_settings
    import capo_medialive.types.hls_basic_put_settings
    import capo_medialive.types.hls_media_store_settings
    import capo_medialive.types.hls_s3_settings
    import capo_medialive.types.hls_webdav_settings


class HlsCdnSettings(TypedDict, closed=True):
    hls_akamai_settings: NotRequired[
        "capo_medialive.types.hls_akamai_settings.HlsAkamaiSettings"
    ]
    hls_basic_put_settings: NotRequired[
        "capo_medialive.types.hls_basic_put_settings.HlsBasicPutSettings"
    ]
    hls_media_store_settings: NotRequired[
        "capo_medialive.types.hls_media_store_settings.HlsMediaStoreSettings"
    ]
    hls_s3_settings: NotRequired["capo_medialive.types.hls_s3_settings.HlsS3Settings"]
    hls_webdav_settings: NotRequired[
        "capo_medialive.types.hls_webdav_settings.HlsWebdavSettings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: HlsCdnSettings) -> dict:
    out: dict = {}
    if "hls_akamai_settings" in value:
        import capo_medialive.types.hls_akamai_settings

        out["hlsAkamaiSettings"] = (
            capo_medialive.types.hls_akamai_settings._serialize_json(
                value["hls_akamai_settings"]
            )
        )
    if "hls_basic_put_settings" in value:
        import capo_medialive.types.hls_basic_put_settings

        out["hlsBasicPutSettings"] = (
            capo_medialive.types.hls_basic_put_settings._serialize_json(
                value["hls_basic_put_settings"]
            )
        )
    if "hls_media_store_settings" in value:
        import capo_medialive.types.hls_media_store_settings

        out["hlsMediaStoreSettings"] = (
            capo_medialive.types.hls_media_store_settings._serialize_json(
                value["hls_media_store_settings"]
            )
        )
    if "hls_s3_settings" in value:
        import capo_medialive.types.hls_s3_settings

        out["hlsS3Settings"] = capo_medialive.types.hls_s3_settings._serialize_json(
            value["hls_s3_settings"]
        )
    if "hls_webdav_settings" in value:
        import capo_medialive.types.hls_webdav_settings

        out["hlsWebdavSettings"] = (
            capo_medialive.types.hls_webdav_settings._serialize_json(
                value["hls_webdav_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> HlsCdnSettings:
    out: HlsCdnSettings = {}  # type: ignore[typeddict-item]
    if data.get("hlsAkamaiSettings") is not None:
        import capo_medialive.types.hls_akamai_settings

        out["hls_akamai_settings"] = (
            capo_medialive.types.hls_akamai_settings._deserialize_json(
                data["hlsAkamaiSettings"]
            )
        )
    if data.get("hlsBasicPutSettings") is not None:
        import capo_medialive.types.hls_basic_put_settings

        out["hls_basic_put_settings"] = (
            capo_medialive.types.hls_basic_put_settings._deserialize_json(
                data["hlsBasicPutSettings"]
            )
        )
    if data.get("hlsMediaStoreSettings") is not None:
        import capo_medialive.types.hls_media_store_settings

        out["hls_media_store_settings"] = (
            capo_medialive.types.hls_media_store_settings._deserialize_json(
                data["hlsMediaStoreSettings"]
            )
        )
    if data.get("hlsS3Settings") is not None:
        import capo_medialive.types.hls_s3_settings

        out["hls_s3_settings"] = capo_medialive.types.hls_s3_settings._deserialize_json(
            data["hlsS3Settings"]
        )
    if data.get("hlsWebdavSettings") is not None:
        import capo_medialive.types.hls_webdav_settings

        out["hls_webdav_settings"] = (
            capo_medialive.types.hls_webdav_settings._deserialize_json(
                data["hlsWebdavSettings"]
            )
        )
    return out
