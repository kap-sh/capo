"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeStreamDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.date_time
    import capo_transcribe_streaming.types.iam_role_arn
    import capo_transcribe_streaming.types.medical_scribe_channel_definitions
    import capo_transcribe_streaming.types.medical_scribe_encryption_settings
    import capo_transcribe_streaming.types.medical_scribe_language_code
    import capo_transcribe_streaming.types.medical_scribe_media_encoding
    import capo_transcribe_streaming.types.medical_scribe_media_sample_rate_hertz
    import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_result
    import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings
    import capo_transcribe_streaming.types.medical_scribe_stream_status
    import capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method
    import capo_transcribe_streaming.types.nullable_boolean
    import capo_transcribe_streaming.types.session_id
    import capo_transcribe_streaming.types.vocabulary_filter_name
    import capo_transcribe_streaming.types.vocabulary_name


class MedicalScribeStreamDetails(TypedDict, closed=True):
    session_id: NotRequired["capo_transcribe_streaming.types.session_id.SessionId"]
    """<p>The identifier of the HealthScribe streaming session.</p>"""
    stream_created_at: NotRequired["capo_transcribe_streaming.types.date_time.DateTime"]
    """<p>The date and time when the HealthScribe streaming session was created.</p>"""
    stream_ended_at: NotRequired["capo_transcribe_streaming.types.date_time.DateTime"]
    """<p>The date and time when the HealthScribe streaming session was ended.</p>"""
    language_code: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_language_code.MedicalScribeLanguageCode"
    ]
    """<p>The Language Code of the HealthScribe streaming session.</p>"""
    media_sample_rate_hertz: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_media_sample_rate_hertz.MedicalScribeMediaSampleRateHertz"
    ]
    """<p>The sample rate (in hertz) of the HealthScribe streaming session.</p>"""
    media_encoding: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_media_encoding.MedicalScribeMediaEncoding"
    ]
    """<p>The Media Encoding of the HealthScribe streaming session.</p>"""
    vocabulary_name: NotRequired[
        "capo_transcribe_streaming.types.vocabulary_name.VocabularyName"
    ]
    """<p>The vocabulary name of the HealthScribe streaming session.</p>"""
    vocabulary_filter_name: NotRequired[
        "capo_transcribe_streaming.types.vocabulary_filter_name.VocabularyFilterName"
    ]
    """<p>The name of the vocabulary filter used for the HealthScribe streaming session .</p>"""
    vocabulary_filter_method: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method.MedicalScribeVocabularyFilterMethod"
    ]
    """<p>The method of the vocabulary filter for the HealthScribe streaming session.</p>"""
    resource_access_role_arn: NotRequired[
        "capo_transcribe_streaming.types.iam_role_arn.IamRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the role used in the HealthScribe streaming session.</p>"""
    channel_definitions: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_channel_definitions.MedicalScribeChannelDefinitions"
    ]
    """<p>The Channel Definitions of the HealthScribe streaming session.</p>"""
    encryption_settings: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_encryption_settings.MedicalScribeEncryptionSettings"
    ]
    """<p>The Encryption Settings of the HealthScribe streaming session.</p>"""
    stream_status: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_stream_status.MedicalScribeStreamStatus"
    ]
    """<p>The streaming status of the HealthScribe streaming session.</p> <p>Possible Values:</p> <ul> <li> <p> <code>IN_PROGRESS</code> </p> </li> <li> <p> <code>PAUSED</code> </p> </li> <li> <p> <code>FAILED</code> </p> </li> <li> <p> <code>COMPLETED</code> </p> </li> </ul> <note> <p>This status is specific to real-time streaming. A <code>COMPLETED</code> status doesn't mean that the post-stream analytics is complete. To get status of an analytics result, check the <code>Status</code> field for the analytics result within the <code>MedicalScribePostStreamAnalyticsResult</code>. For example, you can view the status of the <code>ClinicalNoteGenerationResult</code>. </p> </note>"""
    post_stream_analytics_settings: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings.MedicalScribePostStreamAnalyticsSettings"
    ]
    """<p>The post-stream analytics settings of the HealthScribe streaming session.</p>"""
    post_stream_analytics_result: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_result.MedicalScribePostStreamAnalyticsResult"
    ]
    """<p>The result of post-stream analytics for the HealthScribe streaming session.</p>"""
    medical_scribe_context_provided: NotRequired[
        "capo_transcribe_streaming.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Indicates whether the <code>MedicalScribeContext</code> object was provided when the stream was started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalScribeStreamDetails:
    out: MedicalScribeStreamDetails = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("StreamCreatedAt") is not None:
        import capo_transcribe_streaming.types.date_time

        out["stream_created_at"] = (
            capo_transcribe_streaming.types.date_time._deserialize_json(
                data["StreamCreatedAt"]
            )
        )
    if data.get("StreamEndedAt") is not None:
        import capo_transcribe_streaming.types.date_time

        out["stream_ended_at"] = (
            capo_transcribe_streaming.types.date_time._deserialize_json(
                data["StreamEndedAt"]
            )
        )
    if data.get("LanguageCode") is not None:
        import capo_transcribe_streaming.types.medical_scribe_language_code

        out["language_code"] = (
            capo_transcribe_streaming.types.medical_scribe_language_code._deserialize_json(
                data["LanguageCode"]
            )
        )
    if data.get("MediaSampleRateHertz") is not None:
        out["media_sample_rate_hertz"] = data["MediaSampleRateHertz"]
    if data.get("MediaEncoding") is not None:
        import capo_transcribe_streaming.types.medical_scribe_media_encoding

        out["media_encoding"] = (
            capo_transcribe_streaming.types.medical_scribe_media_encoding._deserialize_json(
                data["MediaEncoding"]
            )
        )
    if data.get("VocabularyName") is not None:
        out["vocabulary_name"] = data["VocabularyName"]
    if data.get("VocabularyFilterName") is not None:
        out["vocabulary_filter_name"] = data["VocabularyFilterName"]
    if data.get("VocabularyFilterMethod") is not None:
        import capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method

        out["vocabulary_filter_method"] = (
            capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method._deserialize_json(
                data["VocabularyFilterMethod"]
            )
        )
    if data.get("ResourceAccessRoleArn") is not None:
        out["resource_access_role_arn"] = data["ResourceAccessRoleArn"]
    if data.get("ChannelDefinitions") is not None:
        import capo_transcribe_streaming.types.medical_scribe_channel_definitions

        out["channel_definitions"] = (
            capo_transcribe_streaming.types.medical_scribe_channel_definitions._deserialize_json(
                data["ChannelDefinitions"]
            )
        )
    if data.get("EncryptionSettings") is not None:
        import capo_transcribe_streaming.types.medical_scribe_encryption_settings

        out["encryption_settings"] = (
            capo_transcribe_streaming.types.medical_scribe_encryption_settings._deserialize_json(
                data["EncryptionSettings"]
            )
        )
    if data.get("StreamStatus") is not None:
        import capo_transcribe_streaming.types.medical_scribe_stream_status

        out["stream_status"] = (
            capo_transcribe_streaming.types.medical_scribe_stream_status._deserialize_json(
                data["StreamStatus"]
            )
        )
    if data.get("PostStreamAnalyticsSettings") is not None:
        import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings

        out["post_stream_analytics_settings"] = (
            capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings._deserialize_json(
                data["PostStreamAnalyticsSettings"]
            )
        )
    if data.get("PostStreamAnalyticsResult") is not None:
        import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_result

        out["post_stream_analytics_result"] = (
            capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_result._deserialize_json(
                data["PostStreamAnalyticsResult"]
            )
        )
    if data.get("MedicalScribeContextProvided") is not None:
        out["medical_scribe_context_provided"] = data["MedicalScribeContextProvided"]
    return out
