"""Generated from Smithy shape ``com.amazonaws.context#StartTaskRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control_config
    import capo_context.types.agent_context_identifier
    import capo_context.types.client_token
    import capo_context.types.task_description
    import capo_context.types.task_input_configuration


class StartTaskRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context, as an ID or ARN.</p>"""
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the request completes no more than one time. The token is scoped to your account and the agent context. If you reuse a token on the same agent context with different parameters, the request fails with <code>ValidationException</code>.</p>"""
    description: NotRequired["capo_context.types.task_description.TaskDescription"]
    """<p>A description of the task. Up to 1,024 characters, with no control characters.</p>"""
    input_configuration: (
        "capo_context.types.task_input_configuration.TaskInputConfiguration"
    )
    """<p>What the task imports. Set exactly one member. The member that you set determines the task's <code>type</code>.</p>"""
    access_control_config: NotRequired[
        "capo_context.types.access_control_config.AccessControlConfig"
    ]
    """<p>Who can see the content that the task adds to the agent context. AWS Context supports only one entry: <code>ALLOW</code> with <code>principalId</code> <code>*</code>, so that every reader of the agent context can see it. If you omit it or send no entries, AWS Context uses that entry. If you name any other principal, include a <code>DENY</code> entry, or send more than one entry, the request fails with <code>ValidationException</code>, and no task is started.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartTaskRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_context.types.task_input_configuration

    out["inputConfiguration"] = (
        capo_context.types.task_input_configuration.serialize_cbor(
            value["input_configuration"]
        )
    )
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["accessControlConfig"] = (
            capo_context.types.access_control_config.serialize_cbor(
                value["access_control_config"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> StartTaskRequest:
    out: StartTaskRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("inputConfiguration") is not None:
        import capo_context.types.task_input_configuration

        out["input_configuration"] = (
            capo_context.types.task_input_configuration.deserialize_cbor(
                data["inputConfiguration"]
            )
        )
    else:
        out["input_configuration"] = {"$unknown": {"name": ""}}
    if data.get("accessControlConfig") is not None:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.deserialize_cbor(
                data["accessControlConfig"]
            )
        )
    return out


def redact_sensitive(value: StartTaskRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "input_configuration" in value:
        import capo_context.types.task_input_configuration

        out["input_configuration"] = (
            capo_context.types.task_input_configuration.redact_sensitive(
                value["input_configuration"]
            )
        )
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.redact_sensitive(
                value["access_control_config"]
            )
        )
    return out
