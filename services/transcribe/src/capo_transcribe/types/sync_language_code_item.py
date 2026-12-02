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
def serialize_aws_json_1_1(value: SyncLanguageCodeItem) -> dict:
    out: dict = {}
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = (
            capo_transcribe.types.sync_language_code.serialize_aws_json_1_1(
                value["language_code"]
            )
        )
    if "duration_in_seconds" in value:
        out["DurationInSeconds"] = (
            "NaN"
            if value["duration_in_seconds"] != value["duration_in_seconds"]
            else "Infinity"
            if value["duration_in_seconds"] == float("inf")
            else "-Infinity"
            if value["duration_in_seconds"] == float("-inf")
            else value["duration_in_seconds"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SyncLanguageCodeItem:
    out: SyncLanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncLanguageCodeItem) -> dict:
    out: dict = {}
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = capo_transcribe.types.sync_language_code.serialize_cbor(
            value["language_code"]
        )
    if "duration_in_seconds" in value:
        out["DurationInSeconds"] = value["duration_in_seconds"]
    return out


def deserialize_cbor(data: dict) -> SyncLanguageCodeItem:
    out: SyncLanguageCodeItem = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_cbor(
                data["LanguageCode"]
            )
        )
    if data.get("DurationInSeconds") is not None:
        out["duration_in_seconds"] = float(data["DurationInSeconds"])
    return out
