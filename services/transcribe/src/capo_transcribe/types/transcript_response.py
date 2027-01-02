"""Generated from Smithy shape ``com.amazonaws.transcribe#TranscriptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.transcribe_audio_metadata
    import capo_transcribe.types.transcribe_audio_results


class TranscriptResponse(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_transcribe.types.transcribe_audio_metadata.TranscribeAudioMetadata"
    ]
    """<p>Information about your audio, such as the detected language, format, and sample rate.</p>"""
    results: NotRequired[
        "capo_transcribe.types.transcribe_audio_results.TranscribeAudioResults"
    ]
    """<p>Your unredacted transcript.</p> <p>If you set <code>RedactionOutput</code> to <code>redacted</code>, Amazon Transcribe doesn't return this field. Use <code>RedactedResults</code> instead.</p>"""
    redacted_results: NotRequired[
        "capo_transcribe.types.transcribe_audio_results.TranscribeAudioResults"
    ]
    """<p>Your transcript with personally identifiable information (PII) redacted. Present only if you included <code>ContentRedaction</code> in your request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TranscriptResponse:
    out: TranscriptResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_transcribe.types.transcribe_audio_metadata

        out["metadata"] = (
            capo_transcribe.types.transcribe_audio_metadata._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    if data.get("Results") is not None:
        import capo_transcribe.types.transcribe_audio_results

        out["results"] = (
            capo_transcribe.types.transcribe_audio_results._deserialize_aws_json_1_1(
                data["Results"]
            )
        )
    if data.get("RedactedResults") is not None:
        import capo_transcribe.types.transcribe_audio_results

        out["redacted_results"] = (
            capo_transcribe.types.transcribe_audio_results._deserialize_aws_json_1_1(
                data["RedactedResults"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TranscriptResponse:
    out: TranscriptResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_transcribe.types.transcribe_audio_metadata

        out["metadata"] = (
            capo_transcribe.types.transcribe_audio_metadata._deserialize_cbor(
                data["Metadata"]
            )
        )
    if data.get("Results") is not None:
        import capo_transcribe.types.transcribe_audio_results

        out["results"] = (
            capo_transcribe.types.transcribe_audio_results._deserialize_cbor(
                data["Results"]
            )
        )
    if data.get("RedactedResults") is not None:
        import capo_transcribe.types.transcribe_audio_results

        out["redacted_results"] = (
            capo_transcribe.types.transcribe_audio_results._deserialize_cbor(
                data["RedactedResults"]
            )
        )
    return out
