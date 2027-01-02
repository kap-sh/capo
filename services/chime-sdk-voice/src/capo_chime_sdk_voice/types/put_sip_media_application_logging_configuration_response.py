"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutSipMediaApplicationLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application_logging_configuration


class PutSipMediaApplicationLoggingConfigurationResponse(TypedDict, closed=True):
    sip_media_application_logging_configuration: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application_logging_configuration.SipMediaApplicationLoggingConfiguration"
    ]
    """<p>The updated logging configuration for the specified SIP media application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSipMediaApplicationLoggingConfigurationResponse:
    out: PutSipMediaApplicationLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplicationLoggingConfiguration") is not None:
        import capo_chime_sdk_voice.types.sip_media_application_logging_configuration

        out["sip_media_application_logging_configuration"] = (
            capo_chime_sdk_voice.types.sip_media_application_logging_configuration._deserialize_json(
                data["SipMediaApplicationLoggingConfiguration"]
            )
        )
    return out
