"""Generated from Smithy shape ``com.amazonaws.transcribe#TranscribeAudioResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.sync_output_configuration
    import capo_transcribe.types.transcript_response


class TranscribeAudioResponse(TypedDict, closed=True):
    output_configuration: NotRequired[
        "capo_transcribe.types.sync_output_configuration.SyncOutputConfiguration"
    ]
    """<p>The Amazon S3 location where your transcript was written. Present only if you included <code>OutputConfiguration</code> in your request. In that case, <code>TranscriptResponse</code> isn't returned.</p>"""
    transcript_response: NotRequired[
        "capo_transcribe.types.transcript_response.TranscriptResponse"
    ]
    """<p>Your transcript and information about your audio. Present only if you didn't include <code>OutputConfiguration</code> in your request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TranscribeAudioResponse:
    out: TranscribeAudioResponse = {}  # type: ignore[typeddict-item]
    if data.get("OutputConfiguration") is not None:
        import capo_transcribe.types.sync_output_configuration

        out["output_configuration"] = (
            capo_transcribe.types.sync_output_configuration._deserialize_aws_json_1_1(
                data["OutputConfiguration"]
            )
        )
    if data.get("TranscriptResponse") is not None:
        import capo_transcribe.types.transcript_response

        out["transcript_response"] = (
            capo_transcribe.types.transcript_response._deserialize_aws_json_1_1(
                data["TranscriptResponse"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TranscribeAudioResponse:
    out: TranscribeAudioResponse = {}  # type: ignore[typeddict-item]
    if data.get("OutputConfiguration") is not None:
        import capo_transcribe.types.sync_output_configuration

        out["output_configuration"] = (
            capo_transcribe.types.sync_output_configuration._deserialize_cbor(
                data["OutputConfiguration"]
            )
        )
    if data.get("TranscriptResponse") is not None:
        import capo_transcribe.types.transcript_response

        out["transcript_response"] = (
            capo_transcribe.types.transcript_response._deserialize_cbor(
                data["TranscriptResponse"]
            )
        )
    return out
