"""Generated from Smithy shape ``com.amazonaws.transcribe#LanguageCodeItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.duration_in_seconds
    import capo_transcribe.types.language_code


class LanguageCodeItem(TypedDict, closed=True):
    language_code: NotRequired["capo_transcribe.types.language_code.LanguageCode"]
    """<p>Provides the language code for each language identified in your media.</p>"""
    duration_in_seconds: NotRequired[
        "capo_transcribe.types.duration_in_seconds.DurationInSeconds"
    ]
    """<p>Provides the total time, in seconds, each identified language is spoken in your media.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LanguageCodeItem:
    out: LanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.language_code

        out["language_code"] = (
            capo_transcribe.types.language_code._deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LanguageCodeItem:
    out: LanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.language_code

        out["language_code"] = capo_transcribe.types.language_code._deserialize_cbor(
            data["LanguageCode"]
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out
