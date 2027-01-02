"""Generated from Smithy shape ``com.amazonaws.connect#VoiceCallEntryPointParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_id
    import capo_connect.types.phone_number
    import capo_connect.types.transcription_language_code_list


class VoiceCallEntryPointParameters(TypedDict, closed=True):
    source_phone_number: NotRequired["capo_connect.types.phone_number.PhoneNumber"]
    """<p>The source phone number for the test.</p>"""
    destination_phone_number: NotRequired["capo_connect.types.phone_number.PhoneNumber"]
    """<p>The destination phone number for the test.</p>"""
    flow_id: NotRequired["capo_connect.types.contact_flow_id.ContactFlowId"]
    """<p>The flow identifier for the test.</p>"""
    transcription_language_codes: NotRequired[
        "capo_connect.types.transcription_language_code_list.TranscriptionLanguageCodeList"
    ]
    """<p>The language codes that Amazon Connect uses to transcribe the voice call during the test, for example <code>en-US</code>. You can specify up to 5 unique codes. If you specify more than one code, Amazon Connect identifies the language automatically from those codes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceCallEntryPointParameters) -> dict:
    out: dict = {}
    if "source_phone_number" in value:
        out["SourcePhoneNumber"] = value["source_phone_number"]
    if "destination_phone_number" in value:
        out["DestinationPhoneNumber"] = value["destination_phone_number"]
    if "flow_id" in value:
        out["FlowId"] = value["flow_id"]
    if "transcription_language_codes" in value:
        import capo_connect.types.transcription_language_code_list

        out["TranscriptionLanguageCodes"] = (
            capo_connect.types.transcription_language_code_list._serialize_json(
                value["transcription_language_codes"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VoiceCallEntryPointParameters:
    out: VoiceCallEntryPointParameters = {}  # type: ignore[typeddict-item]
    if data.get("SourcePhoneNumber") is not None:
        out["source_phone_number"] = data["SourcePhoneNumber"]
    if data.get("DestinationPhoneNumber") is not None:
        out["destination_phone_number"] = data["DestinationPhoneNumber"]
    if data.get("FlowId") is not None:
        out["flow_id"] = data["FlowId"]
    if data.get("TranscriptionLanguageCodes") is not None:
        import capo_connect.types.transcription_language_code_list

        out["transcription_language_codes"] = (
            capo_connect.types.transcription_language_code_list._deserialize_json(
                data["TranscriptionLanguageCodes"]
            )
        )
    return out
