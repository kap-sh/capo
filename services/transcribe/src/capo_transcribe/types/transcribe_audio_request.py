"""Generated from Smithy shape ``com.amazonaws.transcribe#TranscribeAudioRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.boolean
    import capo_transcribe.types.content_redaction
    import capo_transcribe.types.language_detection_mode
    import capo_transcribe.types.max_speakers
    import capo_transcribe.types.sync_language
    import capo_transcribe.types.sync_language_options
    import capo_transcribe.types.sync_media
    import capo_transcribe.types.sync_output_configuration
    import capo_transcribe.types.vocabulary_filter_settings
    import capo_transcribe.types.vocabulary_settings_list


class TranscribeAudioRequest(TypedDict, closed=True):
    media: "capo_transcribe.types.sync_media.SyncMedia"
    """<p>The audio to transcribe. Specify exactly one of <code>MediaBytes</code> or <code>MediaFileUri</code>.</p> <p>Audio sent in the request (<code>MediaBytes</code>) can be up to 25 MB. Audio in Amazon S3 (<code>MediaFileUri</code>) can be up to 500 MB.</p>"""
    language: NotRequired["capo_transcribe.types.sync_language.SyncLanguage"]
    """<p>The language spoken in your audio, as a base language code (for example, <code>en</code> or <code>es</code>).</p> <p>Include either <code>Language</code> or <code>LanguageDetectionMode</code> in your request, but not both.</p>"""
    language_detection_mode: NotRequired[
        "capo_transcribe.types.language_detection_mode.LanguageDetectionMode"
    ]
    """<p>Enables automatic language identification. Use <code>IDENTIFY_LANGUAGE</code> if your audio contains a single language that you don't know in advance.</p> <p>You can optionally include <code>LanguageOptions</code> to limit identification to languages you think may be present, which can improve accuracy.</p> <p>Amazon Transcribe returns the identified language, as a locale (for example, <code>en-US</code>), in the response metadata.</p> <p>Include either <code>Language</code> or <code>LanguageDetectionMode</code> in your request, but not both.</p>"""
    language_options: NotRequired[
        "capo_transcribe.types.sync_language_options.SyncLanguageOptions"
    ]
    """<p>A list of two or more languages that you think may be present in your audio, as base language codes (for example, <code>en</code> and <code>es</code>). Each language can appear only once. A list with only one language returns a <code>BadRequestException</code>.</p> <p>You can use <code>LanguageOptions</code> only with <code>LanguageDetectionMode</code>.</p>"""
    channel_identification: NotRequired["capo_transcribe.types.boolean.Boolean"]
    """<p>Enables channel identification in multi-channel audio. Each channel is transcribed independently, and each item in the transcript is labeled with its channel.</p> <p>Channel identification supports up to two channels.</p>"""
    show_speaker_labels: NotRequired["capo_transcribe.types.boolean.Boolean"]
    """<p>Enables speaker partitioning (diarization) in your transcript. Speaker partitioning labels the speech from individual speakers in your media file.</p> <p>If you set <code>ShowSpeakerLabels</code> to <code>true</code>, you must also include <code>MaxSpeakerLabels</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html">Partitioning speakers (diarization)</a>.</p>"""
    max_speaker_labels: NotRequired["capo_transcribe.types.max_speakers.MaxSpeakers"]
    """<p>Specify the maximum number of speakers you want to partition in your media.</p> <p>Note that if your media contains more speakers than the specified number, Amazon Transcribe treats multiple speakers as a single speaker.</p> <p>You can set <code>MaxSpeakerLabels</code> only if <code>ShowSpeakerLabels</code> is <code>true</code>.</p>"""
    vocabulary_settings: NotRequired[
        "capo_transcribe.types.vocabulary_settings_list.VocabularySettingsList"
    ]
    """<p>Custom vocabularies to apply to your transcript, with one entry per language. In each entry, you can reference a custom vocabulary you created or provide phrases inline. All entries must use the same type, either all by name or all inline.</p> <p>If you specify <code>Language</code>, include exactly one entry, and its <code>Language</code> must match. If you use <code>LanguageDetectionMode</code>, you can include one entry for each language in <code>LanguageOptions</code>.</p>"""
    vocabulary_filter_settings: NotRequired[
        "capo_transcribe.types.vocabulary_filter_settings.VocabularyFilterSettings"
    ]
    """<p>Custom vocabulary filters to apply to your transcript, and how to apply them.</p>"""
    content_redaction: NotRequired[
        "capo_transcribe.types.content_redaction.ContentRedaction"
    ]
    """<p>Redacts personally identifiable information (PII) from your transcript. Amazon Transcribe returns the redacted transcript in <code>RedactedResults</code>.</p> <p>If you set <code>RedactionOutput</code> to <code>redacted_and_unredacted</code>, Amazon Transcribe also returns the unredacted transcript in <code>Results</code>.</p> <p>In Sync, content redaction has these limits:</p> <ul> <li> <p> <b>Languages:</b> English (<code>en</code>), Spanish (<code>es</code>), French (<code>fr</code>), Italian (<code>it</code>), German (<code>de</code>), and Portuguese (<code>pt</code>).</p> </li> <li> <p> <b>Language identification:</b> If you use <code>LanguageDetectionMode</code>, you must also include <code>LanguageOptions</code>, and every language in it must be one of the languages above. A request that has no <code>LanguageOptions</code>, or that lists a language that isn't supported, returns a <code>BadRequestException</code>.</p> </li> <li> <p> <b>Regions:</b> Content redaction isn't available in the South America (São Paulo) Region (<code>sa-east-1</code>). It's available in the other Amazon Web Services Regions where Sync is available.</p> </li> </ul>"""
    output_configuration: NotRequired[
        "capo_transcribe.types.sync_output_configuration.SyncOutputConfiguration"
    ]
    """<p>Writes the transcript to an Amazon S3 location instead of returning it in the response. If you include <code>OutputConfiguration</code>, the response contains only the output location.</p> <p>You must have write permission for the location you specify.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: TranscribeAudioRequest) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_media

    out["Media"] = capo_transcribe.types.sync_media.serialize_aws_json_1_1(
        value["media"]
    )
    if "language" in value:
        import capo_transcribe.types.sync_language

        out["Language"] = capo_transcribe.types.sync_language.serialize_aws_json_1_1(
            value["language"]
        )
    if "language_detection_mode" in value:
        import capo_transcribe.types.language_detection_mode

        out["LanguageDetectionMode"] = (
            capo_transcribe.types.language_detection_mode.serialize_aws_json_1_1(
                value["language_detection_mode"]
            )
        )
    if "language_options" in value:
        import capo_transcribe.types.sync_language_options

        out["LanguageOptions"] = (
            capo_transcribe.types.sync_language_options.serialize_aws_json_1_1(
                value["language_options"]
            )
        )
    if "channel_identification" in value:
        out["ChannelIdentification"] = value["channel_identification"]
    if "show_speaker_labels" in value:
        out["ShowSpeakerLabels"] = value["show_speaker_labels"]
    if "max_speaker_labels" in value:
        out["MaxSpeakerLabels"] = value["max_speaker_labels"]
    if "vocabulary_settings" in value:
        import capo_transcribe.types.vocabulary_settings_list

        out["VocabularySettings"] = (
            capo_transcribe.types.vocabulary_settings_list.serialize_aws_json_1_1(
                value["vocabulary_settings"]
            )
        )
    if "vocabulary_filter_settings" in value:
        import capo_transcribe.types.vocabulary_filter_settings

        out["VocabularyFilterSettings"] = (
            capo_transcribe.types.vocabulary_filter_settings.serialize_aws_json_1_1(
                value["vocabulary_filter_settings"]
            )
        )
    if "content_redaction" in value:
        import capo_transcribe.types.content_redaction

        out["ContentRedaction"] = (
            capo_transcribe.types.content_redaction.serialize_aws_json_1_1(
                value["content_redaction"]
            )
        )
    if "output_configuration" in value:
        import capo_transcribe.types.sync_output_configuration

        out["OutputConfiguration"] = (
            capo_transcribe.types.sync_output_configuration.serialize_aws_json_1_1(
                value["output_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> TranscribeAudioRequest:
    out: TranscribeAudioRequest = {}  # type: ignore[typeddict-item]
    if data.get("Media") is not None:
        import capo_transcribe.types.sync_media

        out["media"] = capo_transcribe.types.sync_media.deserialize_aws_json_1_1(
            data["Media"]
        )
    else:
        out["media"] = {"$unknown": {"name": ""}}
    if data.get("Language") is not None:
        import capo_transcribe.types.sync_language

        out["language"] = capo_transcribe.types.sync_language.deserialize_aws_json_1_1(
            data["Language"]
        )
    if data.get("LanguageDetectionMode") is not None:
        import capo_transcribe.types.language_detection_mode

        out["language_detection_mode"] = (
            capo_transcribe.types.language_detection_mode.deserialize_aws_json_1_1(
                data["LanguageDetectionMode"]
            )
        )
    if data.get("LanguageOptions") is not None:
        import capo_transcribe.types.sync_language_options

        out["language_options"] = (
            capo_transcribe.types.sync_language_options.deserialize_aws_json_1_1(
                data["LanguageOptions"]
            )
        )
    if data.get("ChannelIdentification") is not None:
        out["channel_identification"] = data["ChannelIdentification"]
    if data.get("ShowSpeakerLabels") is not None:
        out["show_speaker_labels"] = data["ShowSpeakerLabels"]
    if data.get("MaxSpeakerLabels") is not None:
        out["max_speaker_labels"] = data["MaxSpeakerLabels"]
    if data.get("VocabularySettings") is not None:
        import capo_transcribe.types.vocabulary_settings_list

        out["vocabulary_settings"] = (
            capo_transcribe.types.vocabulary_settings_list.deserialize_aws_json_1_1(
                data["VocabularySettings"]
            )
        )
    if data.get("VocabularyFilterSettings") is not None:
        import capo_transcribe.types.vocabulary_filter_settings

        out["vocabulary_filter_settings"] = (
            capo_transcribe.types.vocabulary_filter_settings.deserialize_aws_json_1_1(
                data["VocabularyFilterSettings"]
            )
        )
    if data.get("ContentRedaction") is not None:
        import capo_transcribe.types.content_redaction

        out["content_redaction"] = (
            capo_transcribe.types.content_redaction.deserialize_aws_json_1_1(
                data["ContentRedaction"]
            )
        )
    if data.get("OutputConfiguration") is not None:
        import capo_transcribe.types.sync_output_configuration

        out["output_configuration"] = (
            capo_transcribe.types.sync_output_configuration.deserialize_aws_json_1_1(
                data["OutputConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TranscribeAudioRequest) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_media

    out["Media"] = capo_transcribe.types.sync_media.serialize_cbor(value["media"])
    if "language" in value:
        import capo_transcribe.types.sync_language

        out["Language"] = capo_transcribe.types.sync_language.serialize_cbor(
            value["language"]
        )
    if "language_detection_mode" in value:
        import capo_transcribe.types.language_detection_mode

        out["LanguageDetectionMode"] = (
            capo_transcribe.types.language_detection_mode.serialize_cbor(
                value["language_detection_mode"]
            )
        )
    if "language_options" in value:
        import capo_transcribe.types.sync_language_options

        out["LanguageOptions"] = (
            capo_transcribe.types.sync_language_options.serialize_cbor(
                value["language_options"]
            )
        )
    if "channel_identification" in value:
        out["ChannelIdentification"] = value["channel_identification"]
    if "show_speaker_labels" in value:
        out["ShowSpeakerLabels"] = value["show_speaker_labels"]
    if "max_speaker_labels" in value:
        out["MaxSpeakerLabels"] = value["max_speaker_labels"]
    if "vocabulary_settings" in value:
        import capo_transcribe.types.vocabulary_settings_list

        out["VocabularySettings"] = (
            capo_transcribe.types.vocabulary_settings_list.serialize_cbor(
                value["vocabulary_settings"]
            )
        )
    if "vocabulary_filter_settings" in value:
        import capo_transcribe.types.vocabulary_filter_settings

        out["VocabularyFilterSettings"] = (
            capo_transcribe.types.vocabulary_filter_settings.serialize_cbor(
                value["vocabulary_filter_settings"]
            )
        )
    if "content_redaction" in value:
        import capo_transcribe.types.content_redaction

        out["ContentRedaction"] = (
            capo_transcribe.types.content_redaction.serialize_cbor(
                value["content_redaction"]
            )
        )
    if "output_configuration" in value:
        import capo_transcribe.types.sync_output_configuration

        out["OutputConfiguration"] = (
            capo_transcribe.types.sync_output_configuration.serialize_cbor(
                value["output_configuration"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> TranscribeAudioRequest:
    out: TranscribeAudioRequest = {}  # type: ignore[typeddict-item]
    if data.get("Media") is not None:
        import capo_transcribe.types.sync_media

        out["media"] = capo_transcribe.types.sync_media.deserialize_cbor(data["Media"])
    else:
        out["media"] = {"$unknown": {"name": ""}}
    if data.get("Language") is not None:
        import capo_transcribe.types.sync_language

        out["language"] = capo_transcribe.types.sync_language.deserialize_cbor(
            data["Language"]
        )
    if data.get("LanguageDetectionMode") is not None:
        import capo_transcribe.types.language_detection_mode

        out["language_detection_mode"] = (
            capo_transcribe.types.language_detection_mode.deserialize_cbor(
                data["LanguageDetectionMode"]
            )
        )
    if data.get("LanguageOptions") is not None:
        import capo_transcribe.types.sync_language_options

        out["language_options"] = (
            capo_transcribe.types.sync_language_options.deserialize_cbor(
                data["LanguageOptions"]
            )
        )
    if data.get("ChannelIdentification") is not None:
        out["channel_identification"] = data["ChannelIdentification"]
    if data.get("ShowSpeakerLabels") is not None:
        out["show_speaker_labels"] = data["ShowSpeakerLabels"]
    if data.get("MaxSpeakerLabels") is not None:
        out["max_speaker_labels"] = data["MaxSpeakerLabels"]
    if data.get("VocabularySettings") is not None:
        import capo_transcribe.types.vocabulary_settings_list

        out["vocabulary_settings"] = (
            capo_transcribe.types.vocabulary_settings_list.deserialize_cbor(
                data["VocabularySettings"]
            )
        )
    if data.get("VocabularyFilterSettings") is not None:
        import capo_transcribe.types.vocabulary_filter_settings

        out["vocabulary_filter_settings"] = (
            capo_transcribe.types.vocabulary_filter_settings.deserialize_cbor(
                data["VocabularyFilterSettings"]
            )
        )
    if data.get("ContentRedaction") is not None:
        import capo_transcribe.types.content_redaction

        out["content_redaction"] = (
            capo_transcribe.types.content_redaction.deserialize_cbor(
                data["ContentRedaction"]
            )
        )
    if data.get("OutputConfiguration") is not None:
        import capo_transcribe.types.sync_output_configuration

        out["output_configuration"] = (
            capo_transcribe.types.sync_output_configuration.deserialize_cbor(
                data["OutputConfiguration"]
            )
        )
    return out
