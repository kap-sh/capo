"""Generated from Smithy shape ``com.amazonaws.bedrock#CreateGuardrailRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_automated_reasoning_policy_config
    import capo_bedrock.types.guardrail_blocked_messaging
    import capo_bedrock.types.guardrail_content_policy_config
    import capo_bedrock.types.guardrail_contextual_grounding_policy_config
    import capo_bedrock.types.guardrail_cross_region_config
    import capo_bedrock.types.guardrail_description
    import capo_bedrock.types.guardrail_name
    import capo_bedrock.types.guardrail_sensitive_information_policy_config
    import capo_bedrock.types.guardrail_topic_policy_config
    import capo_bedrock.types.guardrail_word_policy_config
    import capo_bedrock.types.idempotency_token
    import capo_bedrock.types.kms_key_id
    import capo_bedrock.types.tag_list


class CreateGuardrailRequest(TypedDict, closed=True):
    name: "capo_bedrock.types.guardrail_name.GuardrailName"
    """<p>The name to give the guardrail.</p>"""
    description: NotRequired[
        "capo_bedrock.types.guardrail_description.GuardrailDescription"
    ]
    """<p>A description of the guardrail.</p>"""
    topic_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_topic_policy_config.GuardrailTopicPolicyConfig"
    ]
    """<p>The topic policies to configure for the guardrail.</p>"""
    content_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_content_policy_config.GuardrailContentPolicyConfig"
    ]
    """<p>The content filter policies to configure for the guardrail.</p>"""
    word_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_word_policy_config.GuardrailWordPolicyConfig"
    ]
    """<p>The word policy you configure for the guardrail.</p>"""
    sensitive_information_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_sensitive_information_policy_config.GuardrailSensitiveInformationPolicyConfig"
    ]
    """<p>The sensitive information policy to configure for the guardrail.</p>"""
    contextual_grounding_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_contextual_grounding_policy_config.GuardrailContextualGroundingPolicyConfig"
    ]
    """<p>The contextual grounding policy configuration used to create a guardrail.</p>"""
    automated_reasoning_policy_config: NotRequired[
        "capo_bedrock.types.guardrail_automated_reasoning_policy_config.GuardrailAutomatedReasoningPolicyConfig"
    ]
    """<p>Optional configuration for integrating Automated Reasoning policies with the new guardrail.</p>"""
    cross_region_config: NotRequired[
        "capo_bedrock.types.guardrail_cross_region_config.GuardrailCrossRegionConfig"
    ]
    """<p>The system-defined guardrail profile that you're using with your guardrail. Guardrail profiles define the destination Amazon Web Services Regions where guardrail inference requests can be automatically routed.</p> <p>For more information, see the <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region.html">Amazon Bedrock User Guide</a>.</p>"""
    blocked_input_messaging: (
        "capo_bedrock.types.guardrail_blocked_messaging.GuardrailBlockedMessaging"
    )
    """<p>The message to return when the guardrail blocks a prompt.</p>"""
    blocked_outputs_messaging: (
        "capo_bedrock.types.guardrail_blocked_messaging.GuardrailBlockedMessaging"
    )
    """<p>The message to return when the guardrail blocks a model response.</p>"""
    kms_key_id: NotRequired["capo_bedrock.types.kms_key_id.KmsKeyId"]
    """<p>The ARN of the KMS key that you use to encrypt the guardrail.</p>"""
    tags: NotRequired["capo_bedrock.types.tag_list.TagList"]
    """<p>The tags that you want to attach to the guardrail. </p>"""
    client_request_token: NotRequired[
        "capo_bedrock.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure that the API request completes no more than once. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a> in the <i>Amazon S3 User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateGuardrailRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "topic_policy_config" in value:
        import capo_bedrock.types.guardrail_topic_policy_config

        out["topicPolicyConfig"] = (
            capo_bedrock.types.guardrail_topic_policy_config._serialize_json(
                value["topic_policy_config"]
            )
        )
    if "content_policy_config" in value:
        import capo_bedrock.types.guardrail_content_policy_config

        out["contentPolicyConfig"] = (
            capo_bedrock.types.guardrail_content_policy_config._serialize_json(
                value["content_policy_config"]
            )
        )
    if "word_policy_config" in value:
        import capo_bedrock.types.guardrail_word_policy_config

        out["wordPolicyConfig"] = (
            capo_bedrock.types.guardrail_word_policy_config._serialize_json(
                value["word_policy_config"]
            )
        )
    if "sensitive_information_policy_config" in value:
        import capo_bedrock.types.guardrail_sensitive_information_policy_config

        out["sensitiveInformationPolicyConfig"] = (
            capo_bedrock.types.guardrail_sensitive_information_policy_config._serialize_json(
                value["sensitive_information_policy_config"]
            )
        )
    if "contextual_grounding_policy_config" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_policy_config

        out["contextualGroundingPolicyConfig"] = (
            capo_bedrock.types.guardrail_contextual_grounding_policy_config._serialize_json(
                value["contextual_grounding_policy_config"]
            )
        )
    if "automated_reasoning_policy_config" in value:
        import capo_bedrock.types.guardrail_automated_reasoning_policy_config

        out["automatedReasoningPolicyConfig"] = (
            capo_bedrock.types.guardrail_automated_reasoning_policy_config._serialize_json(
                value["automated_reasoning_policy_config"]
            )
        )
    if "cross_region_config" in value:
        import capo_bedrock.types.guardrail_cross_region_config

        out["crossRegionConfig"] = (
            capo_bedrock.types.guardrail_cross_region_config._serialize_json(
                value["cross_region_config"]
            )
        )
    out["blockedInputMessaging"] = value["blocked_input_messaging"]
    out["blockedOutputsMessaging"] = value["blocked_outputs_messaging"]
    if "kms_key_id" in value:
        out["kmsKeyId"] = value["kms_key_id"]
    if "tags" in value:
        import capo_bedrock.types.tag_list

        out["tags"] = capo_bedrock.types.tag_list._serialize_json(value["tags"])
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    return out


def _redact_sensitive(value: CreateGuardrailRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "topic_policy_config" in value:
        import capo_bedrock.types.guardrail_topic_policy_config

        out["topic_policy_config"] = (
            capo_bedrock.types.guardrail_topic_policy_config._redact_sensitive(
                value["topic_policy_config"]
            )
        )
    if "content_policy_config" in value:
        import capo_bedrock.types.guardrail_content_policy_config

        out["content_policy_config"] = (
            capo_bedrock.types.guardrail_content_policy_config._redact_sensitive(
                value["content_policy_config"]
            )
        )
    if "word_policy_config" in value:
        import capo_bedrock.types.guardrail_word_policy_config

        out["word_policy_config"] = (
            capo_bedrock.types.guardrail_word_policy_config._redact_sensitive(
                value["word_policy_config"]
            )
        )
    if "contextual_grounding_policy_config" in value:
        import capo_bedrock.types.guardrail_contextual_grounding_policy_config

        out["contextual_grounding_policy_config"] = (
            capo_bedrock.types.guardrail_contextual_grounding_policy_config._redact_sensitive(
                value["contextual_grounding_policy_config"]
            )
        )
    if "blocked_input_messaging" in value:
        out["blocked_input_messaging"] = "*** Sensitive Data Redacted ***"
    if "blocked_outputs_messaging" in value:
        out["blocked_outputs_messaging"] = "*** Sensitive Data Redacted ***"
    return out
