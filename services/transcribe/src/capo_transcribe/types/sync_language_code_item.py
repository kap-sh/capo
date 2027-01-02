"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguageCodeItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.duration_in_seconds
    import capo_transcribe.types.sync_language_code


class SyncLanguageCodeItem(TypedDict, closed=True):
    language_code: NotRequired[
        "capo_transcribe.types.sync_language_code.SyncLanguageCode"
    ]
    """<p>The identified language, as a locale (for example, <code>en-US</code>).</p>"""
    duration_in_seconds: NotRequired[
        "capo_transcribe.types.duration_in_seconds.DurationInSeconds"
    ]
    """<p>The total time, in seconds, the identified language is spoken in your audio.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SyncLanguageCodeItem:
    out: SyncLanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code._deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SyncLanguageCodeItem:
    out: SyncLanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code._deserialize_cbor(
                data["LanguageCode"]
            )
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out
