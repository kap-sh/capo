"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdateSipMediaApplicationCallRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.sma_update_call_arguments_map


class UpdateSipMediaApplicationCallRequest(TypedDict, closed=True):
    sip_media_application_id: (
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    )
    """<p>The ID of the SIP media application handling the call.</p>"""
    transaction_id: "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    """<p>The ID of the call transaction.</p>"""
    arguments: "capo_chime_sdk_voice.types.sma_update_call_arguments_map.SMAUpdateCallArgumentsMap"
    """<p>Arguments made available to the Lambda function as part of the <code>CALL_UPDATE_REQUESTED</code> event. Can contain 0-20 key-value pairs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSipMediaApplicationCallRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.sma_update_call_arguments_map

    out["Arguments"] = (
        capo_chime_sdk_voice.types.sma_update_call_arguments_map._serialize_json(
            value["arguments"]
        )
    )
    return out


def _redact_sensitive(value: UpdateSipMediaApplicationCallRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "arguments" in value:
        out["arguments"] = "*** Sensitive Data Redacted ***"
    return out
