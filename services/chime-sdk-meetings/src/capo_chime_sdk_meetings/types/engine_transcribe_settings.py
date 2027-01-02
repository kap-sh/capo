"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#EngineTranscribeSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.boolean
    import capo_chime_sdk_meetings.types.string
    import capo_chime_sdk_meetings.types.transcribe_content_identification_type
    import capo_chime_sdk_meetings.types.transcribe_content_redaction_type
    import capo_chime_sdk_meetings.types.transcribe_language_code
    import capo_chime_sdk_meetings.types.transcribe_language_model_name
    import capo_chime_sdk_meetings.types.transcribe_language_options
    import capo_chime_sdk_meetings.types.transcribe_partial_results_stability
    import capo_chime_sdk_meetings.types.transcribe_pii_entity_types
    import capo_chime_sdk_meetings.types.transcribe_region
    import capo_chime_sdk_meetings.types.transcribe_vocabulary_filter_method
    import capo_chime_sdk_meetings.types.transcribe_vocabulary_names_or_filter_names_string


class EngineTranscribeSettings(TypedDict, closed=True):
    language_code: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_language_code.TranscribeLanguageCode"
    ]
    """<p>Specify the language code that represents the language spoken.</p> <p>If you're unsure of the language spoken in your audio, consider using <code>IdentifyLanguage</code> to enable automatic language identification.</p>"""
    vocabulary_filter_method: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_vocabulary_filter_method.TranscribeVocabularyFilterMethod"
    ]
    """<p>Specify how you want your vocabulary filter applied to your transcript.</p> <p>To replace words with <code>***</code>, choose <code>mask</code>.</p> <p>To delete words, choose <code>remove</code>.</p> <p>To flag words without changing them, choose <code>tag</code>.</p>"""
    vocabulary_filter_name: NotRequired["capo_chime_sdk_meetings.types.string.String"]
    """<p>Specify the name of the custom vocabulary filter that you want to use when processing your transcription. Note that vocabulary filter names are case sensitive. </p> <p>If you use Amazon Transcribe in multiple Regions, the vocabulary filter must be available in Amazon Transcribe in each Region.</p> <p>If you include <code>IdentifyLanguage</code> and want to use one or more vocabulary filters with your transcription, use the <code>VocabularyFilterNames</code> parameter instead.</p>"""
    vocabulary_name: NotRequired["capo_chime_sdk_meetings.types.string.String"]
    """<p>Specify the name of the custom vocabulary that you want to use when processing your transcription. Note that vocabulary names are case sensitive.</p> <p>If you use Amazon Transcribe multiple Regions, the vocabulary must be available in Amazon Transcribe in each Region.</p> <p>If you include <code>IdentifyLanguage</code> and want to use one or more custom vocabularies with your transcription, use the <code>VocabularyNames</code> parameter instead.</p>"""
    region: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_region.TranscribeRegion"
    ]
    """<p>The Amazon Web Services Region in which to use Amazon Transcribe.</p> <p>If you don't specify a Region, then the <a href="https://docs.aws.amazon.com/chime-sdk/latest/APIReference/API_meeting-chime_CreateMeeting.html">MediaRegion</a> of the meeting is used. However, if Amazon Transcribe is not available in the <code>MediaRegion</code>, then a <code>TranscriptFailed</code> event is sent.</p> <p>Use <code>auto</code> to use Amazon Transcribe in a Region near the meeting’s <code>MediaRegion</code>. For more information, refer to <a href="https://docs.aws.amazon.com/chime-sdk/latest/dg/transcription-options.html#choose-region">Choosing a transcription Region</a> in the <i>Amazon Chime SDK Developer Guide</i>.</p>"""
    enable_partial_results_stabilization: (
        "capo_chime_sdk_meetings.types.boolean.Boolean"
    )
    """<p>Enables partial result stabilization for your transcription. Partial result stabilization can reduce latency in your output, but may impact accuracy.</p>"""
    partial_results_stability: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_partial_results_stability.TranscribePartialResultsStability"
    ]
    """<p>Specify the level of stability to use when you enable partial results stabilization (<code>EnablePartialResultsStabilization</code>).</p> <p>Low stability provides the highest accuracy. High stability transcribes faster, but with slightly lower accuracy.</p>"""
    content_identification_type: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_content_identification_type.TranscribeContentIdentificationType"
    ]
    """<p>Labels all personally identifiable information (PII) identified in your transcript. If you don't include <code>PiiEntityTypes</code>, all PII is identified.</p> <note> <p>You can’t set <code>ContentIdentificationType</code> and <code>ContentRedactionType</code>.</p> </note>"""
    content_redaction_type: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_content_redaction_type.TranscribeContentRedactionType"
    ]
    """<p>Content redaction is performed at the segment level. If you don't include <code>PiiEntityTypes</code>, all PII is redacted.</p> <note> <p>You can’t set <code>ContentRedactionType</code> and <code>ContentIdentificationType</code>.</p> </note>"""
    pii_entity_types: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_pii_entity_types.TranscribePiiEntityTypes"
    ]
    """<p>Specify which types of personally identifiable information (PII) you want to redact in your transcript. You can include as many types as you'd like, or you can select <code>ALL</code>.</p> <p>Values must be comma-separated and can include: <code>ADDRESS</code>, <code>BANK_ACCOUNT_NUMBER</code>, <code>BANK_ROUTING</code>, <code>CREDIT_DEBIT_CVV</code>, <code>CREDIT_DEBIT_EXPIRY</code> <code>CREDIT_DEBIT_NUMBER</code>, <code>EMAIL</code>,<code>NAME</code>, <code>PHONE</code>, <code>PIN</code>, <code>SSN</code>, or <code>ALL</code>.</p> <p>Note that if you include <code>PiiEntityTypes</code>, you must also include <code>ContentIdentificationType</code> or <code>ContentRedactionType</code>.</p> <p>If you include <code>ContentRedactionType</code> or <code>ContentIdentificationType</code>, but do not include PiiEntityTypes, all PII is redacted or identified.</p>"""
    language_model_name: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_language_model_name.TranscribeLanguageModelName"
    ]
    """<p>Specify the name of the custom language model that you want to use when processing your transcription. Note that language model names are case sensitive.</p> <p>The language of the specified language model must match the language code. If the languages don't match, the custom language model isn't applied. There are no errors or warnings associated with a language mismatch.</p> <p>If you use Amazon Transcribe in multiple Regions, the custom language model must be available in Amazon Transcribe in each Region.</p>"""
    identify_language: "capo_chime_sdk_meetings.types.boolean.Boolean"
    """<p>Enables automatic language identification for your transcription.</p> <p>If you include <code>IdentifyLanguage</code>, you can optionally use <code>LanguageOptions</code> to include a list of language codes that you think may be present in your audio stream. Including language options can improve transcription accuracy.</p> <p>You can also use <code>PreferredLanguage</code> to include a preferred language. Doing so can help Amazon Transcribe identify the language faster.</p> <p>You must include either <code>LanguageCode</code> or <code>IdentifyLanguage</code>.</p> <p>Language identification can't be combined with custom language models or redaction.</p>"""
    language_options: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_language_options.TranscribeLanguageOptions"
    ]
    """<p>Specify two or more language codes that represent the languages you think may be present in your media; including more than five is not recommended. If you're unsure what languages are present, do not include this parameter.</p> <p>Including language options can improve the accuracy of language identification.</p> <p>If you include <code>LanguageOptions</code>, you must also include <code>IdentifyLanguage</code>.</p> <important> <p>You can only include one language dialect per language. For example, you cannot include <code>en-US</code> and <code>en-AU</code>.</p> </important>"""
    preferred_language: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_language_code.TranscribeLanguageCode"
    ]
    """<p>Specify a preferred language from the subset of languages codes you specified in <code>LanguageOptions</code>.</p> <p>You can only use this parameter if you include <code>IdentifyLanguage</code> and <code>LanguageOptions</code>.</p>"""
    vocabulary_names: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_vocabulary_names_or_filter_names_string.TranscribeVocabularyNamesOrFilterNamesString"
    ]
    """<p>Specify the names of the custom vocabularies that you want to use when processing your transcription. Note that vocabulary names are case sensitive.</p> <p>If you use Amazon Transcribe in multiple Regions, the vocabulary must be available in Amazon Transcribe in each Region.</p> <p>If you don't include <code>IdentifyLanguage</code> and want to use a custom vocabulary with your transcription, use the <code>VocabularyName</code> parameter instead.</p>"""
    vocabulary_filter_names: NotRequired[
        "capo_chime_sdk_meetings.types.transcribe_vocabulary_names_or_filter_names_string.TranscribeVocabularyNamesOrFilterNamesString"
    ]
    """<p>Specify the names of the custom vocabulary filters that you want to use when processing your transcription. Note that vocabulary filter names are case sensitive.</p> <p>If you use Amazon Transcribe in multiple Regions, the vocabulary filter must be available in Amazon Transcribe in each Region.</p> <p> If you're <i>not</i> including <code>IdentifyLanguage</code> and want to use a custom vocabulary filter with your transcription, use the <code>VocabularyFilterName</code> parameter instead.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EngineTranscribeSettings) -> dict:
    out: dict = {}
    if "language_code" in value:
        import capo_chime_sdk_meetings.types.transcribe_language_code

        out["LanguageCode"] = (
            capo_chime_sdk_meetings.types.transcribe_language_code._serialize_json(
                value["language_code"]
            )
        )
    if "vocabulary_filter_method" in value:
        import capo_chime_sdk_meetings.types.transcribe_vocabulary_filter_method

        out["VocabularyFilterMethod"] = (
            capo_chime_sdk_meetings.types.transcribe_vocabulary_filter_method._serialize_json(
                value["vocabulary_filter_method"]
            )
        )
    if "vocabulary_filter_name" in value:
        out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    if "vocabulary_name" in value:
        out["VocabularyName"] = value["vocabulary_name"]
    if "region" in value:
        import capo_chime_sdk_meetings.types.transcribe_region

        out["Region"] = capo_chime_sdk_meetings.types.transcribe_region._serialize_json(
            value["region"]
        )
    out["EnablePartialResultsStabilization"] = value.get(
        "enable_partial_results_stabilization", False
    )
    if "partial_results_stability" in value:
        import capo_chime_sdk_meetings.types.transcribe_partial_results_stability

        out["PartialResultsStability"] = (
            capo_chime_sdk_meetings.types.transcribe_partial_results_stability._serialize_json(
                value["partial_results_stability"]
            )
        )
    if "content_identification_type" in value:
        import capo_chime_sdk_meetings.types.transcribe_content_identification_type

        out["ContentIdentificationType"] = (
            capo_chime_sdk_meetings.types.transcribe_content_identification_type._serialize_json(
                value["content_identification_type"]
            )
        )
    if "content_redaction_type" in value:
        import capo_chime_sdk_meetings.types.transcribe_content_redaction_type

        out["ContentRedactionType"] = (
            capo_chime_sdk_meetings.types.transcribe_content_redaction_type._serialize_json(
                value["content_redaction_type"]
            )
        )
    if "pii_entity_types" in value:
        out["PiiEntityTypes"] = value["pii_entity_types"]
    if "language_model_name" in value:
        out["LanguageModelName"] = value["language_model_name"]
    out["IdentifyLanguage"] = value.get("identify_language", False)
    if "language_options" in value:
        out["LanguageOptions"] = value["language_options"]
    if "preferred_language" in value:
        import capo_chime_sdk_meetings.types.transcribe_language_code

        out["PreferredLanguage"] = (
            capo_chime_sdk_meetings.types.transcribe_language_code._serialize_json(
                value["preferred_language"]
            )
        )
    if "vocabulary_names" in value:
        out["VocabularyNames"] = value["vocabulary_names"]
    if "vocabulary_filter_names" in value:
        out["VocabularyFilterNames"] = value["vocabulary_filter_names"]
    return out
