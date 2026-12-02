"""Generated from Smithy shape ``com.amazonaws.context#CreateChangeSetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.access_control_config
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_operation_list
    import capo_context.types.client_token


class CreateChangeSetRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry with the same token returns the same change set.</p>"""
    access_control_config: NotRequired[
        "capo_context.types.access_control_config.AccessControlConfig"
    ]
    """<p>Who can read the nodes that this change set writes. AWS Context refuses it on a change set that only deletes. If you omit it, every reader of the agent context can read a node that the change creates, and every other node keeps its access control. If you specify it, it replaces the access control of every node that the change set writes, and an absent or empty <code>accessControlList</code> lets nobody read them.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to change, by its ID or ARN.</p>"""
    operations: "capo_context.types.change_set_operation_list.ChangeSetOperationList"
    """<p>The operations to write, each a <code>ChangeSetOperation</code>, from 1 to 1,000. If the list is empty or names the same entity twice, the request fails with <code>ValidationException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateChangeSetRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["accessControlConfig"] = (
            capo_context.types.access_control_config.serialize_cbor(
                value["access_control_config"]
            )
        )
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.change_set_operation_list

    out["operations"] = capo_context.types.change_set_operation_list.serialize_cbor(
        value["operations"]
    )
    return out


def deserialize_cbor(data: dict) -> CreateChangeSetRequest:
    out: CreateChangeSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("accessControlConfig") is not None:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.deserialize_cbor(
                data["accessControlConfig"]
            )
        )
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("operations") is not None:
        import capo_context.types.change_set_operation_list

        out["operations"] = (
            capo_context.types.change_set_operation_list.deserialize_cbor(
                data["operations"]
            )
        )
    else:
        out["operations"] = []
    return out


def redact_sensitive(value: CreateChangeSetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_control_config" in value:
        import capo_context.types.access_control_config

        out["access_control_config"] = (
            capo_context.types.access_control_config.redact_sensitive(
                value["access_control_config"]
            )
        )
    if "operations" in value:
        import capo_context.types.change_set_operation_list

        out["operations"] = (
            capo_context.types.change_set_operation_list.redact_sensitive(
                value["operations"]
            )
        )
    return out
