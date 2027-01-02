"""Generated from Smithy shape ``com.amazonaws.qbusiness#UpdateChatControlsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.blocked_phrases_configuration_update
    import capo_qbusiness.types.client_token
    import capo_qbusiness.types.creator_mode_configuration
    import capo_qbusiness.types.hallucination_reduction_configuration
    import capo_qbusiness.types.orchestration_configuration
    import capo_qbusiness.types.response_scope
    import capo_qbusiness.types.topic_configurations


class UpdateChatControlsConfigurationRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application for which the chat controls are configured.</p>"""
    client_token: NotRequired["capo_qbusiness.types.client_token.ClientToken"]
    """<p>A token that you provide to identify the request to update a Amazon Q Business application chat configuration.</p>"""
    response_scope: NotRequired["capo_qbusiness.types.response_scope.ResponseScope"]
    """<p>The response scope configured for your application. This determines whether your application uses its retrieval augmented generation (RAG) system to generate answers only from your enterprise data, or also uses the large language models (LLM) knowledge to respons to end user questions in chat.</p>"""
    orchestration_configuration: NotRequired[
        "capo_qbusiness.types.orchestration_configuration.OrchestrationConfiguration"
    ]
    """<p> The chat response orchestration settings for your application.</p>"""
    blocked_phrases_configuration_update: NotRequired[
        "capo_qbusiness.types.blocked_phrases_configuration_update.BlockedPhrasesConfigurationUpdate"
    ]
    """<p>The phrases blocked from chat by your chat control configuration.</p>"""
    topic_configurations_to_create_or_update: NotRequired[
        "capo_qbusiness.types.topic_configurations.TopicConfigurations"
    ]
    """<p>The configured topic specific chat controls you want to update.</p>"""
    topic_configurations_to_delete: NotRequired[
        "capo_qbusiness.types.topic_configurations.TopicConfigurations"
    ]
    """<p>The configured topic specific chat controls you want to delete.</p>"""
    creator_mode_configuration: NotRequired[
        "capo_qbusiness.types.creator_mode_configuration.CreatorModeConfiguration"
    ]
    """<p>The configuration details for <code>CREATOR_MODE</code>.</p>"""
    hallucination_reduction_configuration: NotRequired[
        "capo_qbusiness.types.hallucination_reduction_configuration.HallucinationReductionConfiguration"
    ]
    """<p> The hallucination reduction settings for your application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateChatControlsConfigurationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "response_scope" in value:
        import capo_qbusiness.types.response_scope

        out["responseScope"] = capo_qbusiness.types.response_scope._serialize_json(
            value["response_scope"]
        )
    if "orchestration_configuration" in value:
        import capo_qbusiness.types.orchestration_configuration

        out["orchestrationConfiguration"] = (
            capo_qbusiness.types.orchestration_configuration._serialize_json(
                value["orchestration_configuration"]
            )
        )
    if "blocked_phrases_configuration_update" in value:
        import capo_qbusiness.types.blocked_phrases_configuration_update

        out["blockedPhrasesConfigurationUpdate"] = (
            capo_qbusiness.types.blocked_phrases_configuration_update._serialize_json(
                value["blocked_phrases_configuration_update"]
            )
        )
    if "topic_configurations_to_create_or_update" in value:
        import capo_qbusiness.types.topic_configurations

        out["topicConfigurationsToCreateOrUpdate"] = (
            capo_qbusiness.types.topic_configurations._serialize_json(
                value["topic_configurations_to_create_or_update"]
            )
        )
    if "topic_configurations_to_delete" in value:
        import capo_qbusiness.types.topic_configurations

        out["topicConfigurationsToDelete"] = (
            capo_qbusiness.types.topic_configurations._serialize_json(
                value["topic_configurations_to_delete"]
            )
        )
    if "creator_mode_configuration" in value:
        import capo_qbusiness.types.creator_mode_configuration

        out["creatorModeConfiguration"] = (
            capo_qbusiness.types.creator_mode_configuration._serialize_json(
                value["creator_mode_configuration"]
            )
        )
    if "hallucination_reduction_configuration" in value:
        import capo_qbusiness.types.hallucination_reduction_configuration

        out["hallucinationReductionConfiguration"] = (
            capo_qbusiness.types.hallucination_reduction_configuration._serialize_json(
                value["hallucination_reduction_configuration"]
            )
        )
    return out
