"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.boolean
    import capo_transcribe.types.double
    import capo_transcribe.types.item_id
    import capo_transcribe.types.string
    import capo_transcribe.types.sync_language_code
    import capo_transcribe.types.sync_redaction_list


class SyncItem(TypedDict, closed=True):
    id: NotRequired["capo_transcribe.types.item_id.ItemId"]
    """<p>The position of this item in the transcript, starting at 0.</p>"""
    content: NotRequired["capo_transcribe.types.string.String"]
    """<p>The word or punctuation mark. In <code>RedactedResults</code>, Amazon Transcribe replaces redacted words with <code>[PII]</code>.</p>"""
    start_time: NotRequired["capo_transcribe.types.double.Double"]
    """<p>The time, in seconds from the start of your audio, when this item starts.</p>"""
    end_time: NotRequired["capo_transcribe.types.double.Double"]
    """<p>The time, in seconds from the start of your audio, when this item ends.</p>"""
    language_code: NotRequired[
        "capo_transcribe.types.sync_language_code.SyncLanguageCode"
    ]
    """<p>The language of this item, as a locale (for example, <code>en-US</code>).</p>"""
    channel_label: NotRequired["capo_transcribe.types.string.String"]
    """<p>The audio channel this item came from (<code>ch_0</code> or <code>ch_1</code>). Present if you enabled <code>ChannelIdentification</code>.</p> <p>Item start and end times are measured from the start of the audio, separately for each channel.</p>"""
    speaker_label: NotRequired["capo_transcribe.types.string.String"]
    """<p>The speaker of this item (for example, <code>spk_0</code>). Present if you enabled <code>ShowSpeakerLabels</code>.</p>"""
    vocabulary_filter_match: NotRequired["capo_transcribe.types.boolean.Boolean"]
    """<p>Indicates whether this item matched a word in your custom vocabulary filter. Present if you included <code>VocabularyFilterSettings</code>.</p>"""
    redactions: NotRequired[
        "capo_transcribe.types.sync_redaction_list.SyncRedactionList"
    ]
    """<p>The types of personally identifiable information (PII) that Amazon Transcribe redacted from this item. Present only on redacted items in <code>RedactedResults</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SyncItem) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "content" in value:
        out["Content"] = value["content"]
    if "start_time" in value:
        out["StartTime"] = (
            "NaN"
            if value["start_time"] != value["start_time"]
            else "Infinity"
            if value["start_time"] == float("inf")
            else "-Infinity"
            if value["start_time"] == float("-inf")
            else value["start_time"]
        )
    if "end_time" in value:
        out["EndTime"] = (
            "NaN"
            if value["end_time"] != value["end_time"]
            else "Infinity"
            if value["end_time"] == float("inf")
            else "-Infinity"
            if value["end_time"] == float("-inf")
            else value["end_time"]
        )
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = (
            capo_transcribe.types.sync_language_code.serialize_aws_json_1_1(
                value["language_code"]
            )
        )
    if "channel_label" in value:
        out["ChannelLabel"] = value["channel_label"]
    if "speaker_label" in value:
        out["SpeakerLabel"] = value["speaker_label"]
    if "vocabulary_filter_match" in value:
        out["VocabularyFilterMatch"] = value["vocabulary_filter_match"]
    if "redactions" in value:
        import capo_transcribe.types.sync_redaction_list

        out["Redactions"] = (
            capo_transcribe.types.sync_redaction_list.serialize_aws_json_1_1(
                value["redactions"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SyncItem:
    out: SyncItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("StartTime") is not None:
        out["start_time"] = float(data["StartTime"])
    if data.get("EndTime") is not None:
        out["end_time"] = float(data["EndTime"])
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("ChannelLabel") is not None:
        out["channel_label"] = data["ChannelLabel"]
    if data.get("SpeakerLabel") is not None:
        out["speaker_label"] = data["SpeakerLabel"]
    if data.get("VocabularyFilterMatch") is not None:
        out["vocabulary_filter_match"] = data["VocabularyFilterMatch"]
    if data.get("Redactions") is not None:
        import capo_transcribe.types.sync_redaction_list

        out["redactions"] = (
            capo_transcribe.types.sync_redaction_list.deserialize_aws_json_1_1(
                data["Redactions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncItem) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "content" in value:
        out["Content"] = value["content"]
    if "start_time" in value:
        out["StartTime"] = value["start_time"]
    if "end_time" in value:
        out["EndTime"] = value["end_time"]
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = capo_transcribe.types.sync_language_code.serialize_cbor(
            value["language_code"]
        )
    if "channel_label" in value:
        out["ChannelLabel"] = value["channel_label"]
    if "speaker_label" in value:
        out["SpeakerLabel"] = value["speaker_label"]
    if "vocabulary_filter_match" in value:
        out["VocabularyFilterMatch"] = value["vocabulary_filter_match"]
    if "redactions" in value:
        import capo_transcribe.types.sync_redaction_list

        out["Redactions"] = capo_transcribe.types.sync_redaction_list.serialize_cbor(
            value["redactions"]
        )
    return out


def deserialize_cbor(data: dict) -> SyncItem:
    out: SyncItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("StartTime") is not None:
        out["start_time"] = float(data["StartTime"])
    if data.get("EndTime") is not None:
        out["end_time"] = float(data["EndTime"])
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_cbor(
                data["LanguageCode"]
            )
        )
    if data.get("ChannelLabel") is not None:
        out["channel_label"] = data["ChannelLabel"]
    if data.get("SpeakerLabel") is not None:
        out["speaker_label"] = data["SpeakerLabel"]
    if data.get("VocabularyFilterMatch") is not None:
        out["vocabulary_filter_match"] = data["VocabularyFilterMatch"]
    if data.get("Redactions") is not None:
        import capo_transcribe.types.sync_redaction_list

        out["redactions"] = capo_transcribe.types.sync_redaction_list.deserialize_cbor(
            data["Redactions"]
        )
    return out
