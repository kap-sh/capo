"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeConfigurationEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_transcribe_streaming._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.iam_role_arn
    import capo_transcribe_streaming.types.medical_scribe_channel_definitions
    import capo_transcribe_streaming.types.medical_scribe_context
    import capo_transcribe_streaming.types.medical_scribe_encryption_settings
    import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings
    import capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method
    import capo_transcribe_streaming.types.vocabulary_filter_name
    import capo_transcribe_streaming.types.vocabulary_name


class MedicalScribeConfigurationEvent(TypedDict, closed=True):
    vocabulary_name: NotRequired[
        "capo_transcribe_streaming.types.vocabulary_name.VocabularyName"
    ]
    """<p>Specify the name of the custom vocabulary you want to use for your streaming session. Custom vocabulary names are case-sensitive. </p>"""
    vocabulary_filter_name: NotRequired[
        "capo_transcribe_streaming.types.vocabulary_filter_name.VocabularyFilterName"
    ]
    """<p>Specify the name of the custom vocabulary filter you want to include in your streaming session. Custom vocabulary filter names are case-sensitive. </p> <p>If you include <code>VocabularyFilterName</code> in the <code>MedicalScribeConfigurationEvent</code>, you must also include <code>VocabularyFilterMethod</code>. </p>"""
    vocabulary_filter_method: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method.MedicalScribeVocabularyFilterMethod"
    ]
    """<p>Specify how you want your custom vocabulary filter applied to the streaming session.</p> <p>To replace words with <code>***</code>, specify <code>mask</code>. </p> <p>To delete words, specify <code>remove</code>. </p> <p>To flag words without changing them, specify <code>tag</code>. </p>"""
    resource_access_role_arn: "capo_transcribe_streaming.types.iam_role_arn.IamRoleArn"
    """<p>The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 output bucket you specified, and use your KMS key if supplied. If the role that you specify doesn’t have the appropriate permissions, your request fails. </p> <p> IAM role ARNs have the format <code>arn:partition:iam::account:role/role-name-with-path</code>. For example: <code>arn:aws:iam::111122223333:role/Admin</code>. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/transcribe/latest/dg/health-scribe-streaming.html">Amazon Web Services HealthScribe</a>.</p>"""
    channel_definitions: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_channel_definitions.MedicalScribeChannelDefinitions"
    ]
    """<p>Specify which speaker is on which audio channel.</p>"""
    encryption_settings: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_encryption_settings.MedicalScribeEncryptionSettings"
    ]
    """<p>Specify the encryption settings for your streaming session.</p>"""
    post_stream_analytics_settings: "capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings.MedicalScribePostStreamAnalyticsSettings"
    """<p>Specify settings for post-stream analytics.</p>"""
    medical_scribe_context: NotRequired[
        "capo_transcribe_streaming.types.medical_scribe_context.MedicalScribeContext"
    ]
    """<p>The <code>MedicalScribeContext</code> object that contains contextual information used to generate customized clinical notes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeConfigurationEvent) -> dict:
    out: dict = {}
    if "vocabulary_name" in value:
        out["VocabularyName"] = value["vocabulary_name"]
    if "vocabulary_filter_name" in value:
        out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    if "vocabulary_filter_method" in value:
        import capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method

        out["VocabularyFilterMethod"] = (
            capo_transcribe_streaming.types.medical_scribe_vocabulary_filter_method._serialize_json(
                value["vocabulary_filter_method"]
            )
        )
    out["ResourceAccessRoleArn"] = value["resource_access_role_arn"]
    if "channel_definitions" in value:
        import capo_transcribe_streaming.types.medical_scribe_channel_definitions

        out["ChannelDefinitions"] = (
            capo_transcribe_streaming.types.medical_scribe_channel_definitions._serialize_json(
                value["channel_definitions"]
            )
        )
    if "encryption_settings" in value:
        import capo_transcribe_streaming.types.medical_scribe_encryption_settings

        out["EncryptionSettings"] = (
            capo_transcribe_streaming.types.medical_scribe_encryption_settings._serialize_json(
                value["encryption_settings"]
            )
        )
    import capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings

    out["PostStreamAnalyticsSettings"] = (
        capo_transcribe_streaming.types.medical_scribe_post_stream_analytics_settings._serialize_json(
            value["post_stream_analytics_settings"]
        )
    )
    if "medical_scribe_context" in value:
        import capo_transcribe_streaming.types.medical_scribe_context

        out["MedicalScribeContext"] = (
            capo_transcribe_streaming.types.medical_scribe_context._serialize_json(
                value["medical_scribe_context"]
            )
        )
    return out


def _serialize_event_json(value: MedicalScribeConfigurationEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "ConfigurationEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()


def _redact_sensitive(value: MedicalScribeConfigurationEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "medical_scribe_context" in value:
        import capo_transcribe_streaming.types.medical_scribe_context

        out["medical_scribe_context"] = (
            capo_transcribe_streaming.types.medical_scribe_context._redact_sensitive(
                value["medical_scribe_context"]
            )
        )
    return out
