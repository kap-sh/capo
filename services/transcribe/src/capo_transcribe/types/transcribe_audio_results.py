"""Generated from Smithy shape ``com.amazonaws.transcribe#TranscribeAudioResults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.string
    import capo_transcribe.types.sync_item_list


class TranscribeAudioResults(TypedDict, closed=True):
    transcript: NotRequired["capo_transcribe.types.string.String"]
    """<p>The full text of your transcript.</p> <p>If you enabled <code>ChannelIdentification</code>, the text of channel <code>ch_0</code> is followed by the text of channel <code>ch_1</code>.</p>"""
    items: NotRequired["capo_transcribe.types.sync_item_list.SyncItemList"]
    """<p>The words and punctuation in your transcript, with timing and any labels you requested.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: TranscribeAudioResults) -> dict:
    out: dict = {}
    if "transcript" in value:
        out["Transcript"] = value["transcript"]
    if "items" in value:
        import capo_transcribe.types.sync_item_list

        out["Items"] = capo_transcribe.types.sync_item_list.serialize_aws_json_1_1(
            value["items"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> TranscribeAudioResults:
    out: TranscribeAudioResults = {}  # type: ignore[typeddict-item]
    if data.get("Transcript") is not None:
        out["transcript"] = data["Transcript"]
    if data.get("Items") is not None:
        import capo_transcribe.types.sync_item_list

        out["items"] = capo_transcribe.types.sync_item_list.deserialize_aws_json_1_1(
            data["Items"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TranscribeAudioResults) -> dict:
    out: dict = {}
    if "transcript" in value:
        out["Transcript"] = value["transcript"]
    if "items" in value:
        import capo_transcribe.types.sync_item_list

        out["Items"] = capo_transcribe.types.sync_item_list.serialize_cbor(
            value["items"]
        )
    return out


def deserialize_cbor(data: dict) -> TranscribeAudioResults:
    out: TranscribeAudioResults = {}  # type: ignore[typeddict-item]
    if data.get("Transcript") is not None:
        out["transcript"] = data["Transcript"]
    if data.get("Items") is not None:
        import capo_transcribe.types.sync_item_list

        out["items"] = capo_transcribe.types.sync_item_list.deserialize_cbor(
            data["Items"]
        )
    return out
