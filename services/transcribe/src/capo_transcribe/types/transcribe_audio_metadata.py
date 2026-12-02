"""Generated from Smithy shape ``com.amazonaws.transcribe#TranscribeAudioMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.media_format
    import capo_transcribe.types.media_sample_rate_hertz
    import capo_transcribe.types.number_of_channels
    import capo_transcribe.types.number_of_speakers
    import capo_transcribe.types.sync_language_code
    import capo_transcribe.types.sync_language_code_list


class TranscribeAudioMetadata(TypedDict, closed=True):
    language_code: NotRequired[
        "capo_transcribe.types.sync_language_code.SyncLanguageCode"
    ]
    """<p>The language of your transcript, as a locale (for example, <code>en-US</code>). Present if you used <code>LanguageDetectionMode</code>.</p>"""
    language_codes: NotRequired[
        "capo_transcribe.types.sync_language_code_list.SyncLanguageCodeList"
    ]
    """<p>The language identified in your audio, and how long it's spoken. Present if you used <code>LanguageDetectionMode</code>.</p>"""
    media_format: NotRequired["capo_transcribe.types.media_format.MediaFormat"]
    """<p>The format of your audio, as detected by Amazon Transcribe.</p>"""
    media_sample_rate_hertz: NotRequired[
        "capo_transcribe.types.media_sample_rate_hertz.MediaSampleRateHertz"
    ]
    """<p>The sample rate of your audio, in hertz, as detected by Amazon Transcribe.</p>"""
    speakers_count: NotRequired[
        "capo_transcribe.types.number_of_speakers.NumberOfSpeakers"
    ]
    """<p>The number of speakers identified in your audio. Present if you enabled <code>ShowSpeakerLabels</code>.</p>"""
    number_of_channels: NotRequired[
        "capo_transcribe.types.number_of_channels.NumberOfChannels"
    ]
    """<p>The number of audio channels in your media. Present if you enabled <code>ChannelIdentification</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: TranscribeAudioMetadata) -> dict:
    out: dict = {}
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = (
            capo_transcribe.types.sync_language_code.serialize_aws_json_1_1(
                value["language_code"]
            )
        )
    if "language_codes" in value:
        import capo_transcribe.types.sync_language_code_list

        out["LanguageCodes"] = (
            capo_transcribe.types.sync_language_code_list.serialize_aws_json_1_1(
                value["language_codes"]
            )
        )
    if "media_format" in value:
        import capo_transcribe.types.media_format

        out["MediaFormat"] = capo_transcribe.types.media_format.serialize_aws_json_1_1(
            value["media_format"]
        )
    if "media_sample_rate_hertz" in value:
        out["MediaSampleRateHertz"] = value["media_sample_rate_hertz"]
    if "speakers_count" in value:
        out["SpeakersCount"] = value["speakers_count"]
    if "number_of_channels" in value:
        out["NumberOfChannels"] = value["number_of_channels"]
    return out


def deserialize_aws_json_1_1(data: dict) -> TranscribeAudioMetadata:
    out: TranscribeAudioMetadata = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_aws_json_1_1(
                data["LanguageCode"]
            )
        )
    if data.get("LanguageCodes") is not None:
        import capo_transcribe.types.sync_language_code_list

        out["language_codes"] = (
            capo_transcribe.types.sync_language_code_list.deserialize_aws_json_1_1(
                data["LanguageCodes"]
            )
        )
    if data.get("MediaFormat") is not None:
        import capo_transcribe.types.media_format

        out["media_format"] = (
            capo_transcribe.types.media_format.deserialize_aws_json_1_1(
                data["MediaFormat"]
            )
        )
    if data.get("MediaSampleRateHertz") is not None:
        out["media_sample_rate_hertz"] = data["MediaSampleRateHertz"]
    if data.get("SpeakersCount") is not None:
        out["speakers_count"] = data["SpeakersCount"]
    if data.get("NumberOfChannels") is not None:
        out["number_of_channels"] = data["NumberOfChannels"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TranscribeAudioMetadata) -> dict:
    out: dict = {}
    if "language_code" in value:
        import capo_transcribe.types.sync_language_code

        out["LanguageCode"] = capo_transcribe.types.sync_language_code.serialize_cbor(
            value["language_code"]
        )
    if "language_codes" in value:
        import capo_transcribe.types.sync_language_code_list

        out["LanguageCodes"] = (
            capo_transcribe.types.sync_language_code_list.serialize_cbor(
                value["language_codes"]
            )
        )
    if "media_format" in value:
        import capo_transcribe.types.media_format

        out["MediaFormat"] = capo_transcribe.types.media_format.serialize_cbor(
            value["media_format"]
        )
    if "media_sample_rate_hertz" in value:
        out["MediaSampleRateHertz"] = value["media_sample_rate_hertz"]
    if "speakers_count" in value:
        out["SpeakersCount"] = value["speakers_count"]
    if "number_of_channels" in value:
        out["NumberOfChannels"] = value["number_of_channels"]
    return out


def deserialize_cbor(data: dict) -> TranscribeAudioMetadata:
    out: TranscribeAudioMetadata = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe.types.sync_language_code

        out["language_code"] = (
            capo_transcribe.types.sync_language_code.deserialize_cbor(
                data["LanguageCode"]
            )
        )
    if data.get("LanguageCodes") is not None:
        import capo_transcribe.types.sync_language_code_list

        out["language_codes"] = (
            capo_transcribe.types.sync_language_code_list.deserialize_cbor(
                data["LanguageCodes"]
            )
        )
    if data.get("MediaFormat") is not None:
        import capo_transcribe.types.media_format

        out["media_format"] = capo_transcribe.types.media_format.deserialize_cbor(
            data["MediaFormat"]
        )
    if data.get("MediaSampleRateHertz") is not None:
        out["media_sample_rate_hertz"] = data["MediaSampleRateHertz"]
    if data.get("SpeakersCount") is not None:
        out["speakers_count"] = data["SpeakersCount"]
    if data.get("NumberOfChannels") is not None:
        out["number_of_channels"] = data["NumberOfChannels"]
    return out
