"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdateMemoryInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.arn
    import capo_bedrock_agentcore_control.types.description
    import capo_bedrock_agentcore_control.types.indexed_keys_list
    import capo_bedrock_agentcore_control.types.memory_id
    import capo_bedrock_agentcore_control.types.modify_memory_strategies
    import capo_bedrock_agentcore_control.types.namespace_keys_list
    import capo_bedrock_agentcore_control.types.non_empty_string
    import capo_bedrock_agentcore_control.types.stream_delivery_resources


class UpdateMemoryInput(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_bedrock_agentcore_control.types.non_empty_string.NonEmptyString"
    ]
    """<p>A client token is used for keeping track of idempotent requests. It can contain a session id which can be around 250 chars, combined with a unique Amazon Web Services identifier.</p>"""
    memory_id: "capo_bedrock_agentcore_control.types.memory_id.MemoryId"
    """<p>The unique identifier of the memory to update.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.description.Description"
    ]
    """<p>The updated description of the AgentCore Memory resource.</p>"""
    event_expiry_duration: NotRequired["int"]
    """<p>The number of days after which memory events expire, between 7 and 3650 days.</p>"""
    memory_execution_role_arn: NotRequired[
        "capo_bedrock_agentcore_control.types.arn.Arn"
    ]
    """<p>The ARN of the IAM role that provides permissions for the AgentCore Memory resource.</p>"""
    memory_strategies: NotRequired[
        "capo_bedrock_agentcore_control.types.modify_memory_strategies.ModifyMemoryStrategies"
    ]
    """<p>The memory strategies to add, modify, or delete.</p>"""
    add_indexed_keys: NotRequired[
        "capo_bedrock_agentcore_control.types.indexed_keys_list.IndexedKeysList"
    ]
    """<p>Additional metadata keys to index. Previously indexed keys cannot be removed.</p>"""
    namespace_keys: NotRequired[
        "capo_bedrock_agentcore_control.types.namespace_keys_list.NamespaceKeysList"
    ]
    """<p>The namespace variable key definitions with validation rules for this memory. This value fully replaces the existing set — any key you omit is removed. Any referenced <code>namespaceKey</code> omission will throw ValidationException.</p>"""
    stream_delivery_resources: NotRequired[
        "capo_bedrock_agentcore_control.types.stream_delivery_resources.StreamDeliveryResources"
    ]
    """<p>Configuration for streaming memory record data to external resources.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMemoryInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "description" in value:
        out["description"] = value["description"]
    if "event_expiry_duration" in value:
        out["eventExpiryDuration"] = value["event_expiry_duration"]
    if "memory_execution_role_arn" in value:
        out["memoryExecutionRoleArn"] = value["memory_execution_role_arn"]
    if "memory_strategies" in value:
        import capo_bedrock_agentcore_control.types.modify_memory_strategies

        out["memoryStrategies"] = (
            capo_bedrock_agentcore_control.types.modify_memory_strategies._serialize_json(
                value["memory_strategies"]
            )
        )
    if "add_indexed_keys" in value:
        import capo_bedrock_agentcore_control.types.indexed_keys_list

        out["addIndexedKeys"] = (
            capo_bedrock_agentcore_control.types.indexed_keys_list._serialize_json(
                value["add_indexed_keys"]
            )
        )
    if "namespace_keys" in value:
        import capo_bedrock_agentcore_control.types.namespace_keys_list

        out["namespaceKeys"] = (
            capo_bedrock_agentcore_control.types.namespace_keys_list._serialize_json(
                value["namespace_keys"]
            )
        )
    if "stream_delivery_resources" in value:
        import capo_bedrock_agentcore_control.types.stream_delivery_resources

        out["streamDeliveryResources"] = (
            capo_bedrock_agentcore_control.types.stream_delivery_resources._serialize_json(
                value["stream_delivery_resources"]
            )
        )
    return out


def _redact_sensitive(value: UpdateMemoryInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "memory_strategies" in value:
        import capo_bedrock_agentcore_control.types.modify_memory_strategies

        out["memory_strategies"] = (
            capo_bedrock_agentcore_control.types.modify_memory_strategies._redact_sensitive(
                value["memory_strategies"]
            )
        )
    return out
