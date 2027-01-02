"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#PutChannelExpirationSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn
    import capo_chime_sdk_messaging.types.expiration_settings


class PutChannelExpirationSettingsResponse(TypedDict, closed=True):
    channel_arn: NotRequired["capo_chime_sdk_messaging.types.chime_arn.ChimeArn"]
    """<p>The channel ARN.</p>"""
    expiration_settings: NotRequired[
        "capo_chime_sdk_messaging.types.expiration_settings.ExpirationSettings"
    ]
    """<p>Settings that control the interval after which a channel is deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutChannelExpirationSettingsResponse:
    out: PutChannelExpirationSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelArn") is not None:
        out["channel_arn"] = data["ChannelArn"]
    if data.get("ExpirationSettings") is not None:
        import capo_chime_sdk_messaging.types.expiration_settings

        out["expiration_settings"] = (
            capo_chime_sdk_messaging.types.expiration_settings._deserialize_json(
                data["ExpirationSettings"]
            )
        )
    return out
