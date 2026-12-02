"""Generated from Smithy shape ``com.amazonaws.context#UpdateChangeSetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.change_set_id
    import capo_context.types.change_set_operation_list
    import capo_context.types.change_set_version_integer
    import capo_context.types.client_token


class UpdateChangeSetRequest(TypedDict, closed=True):
    change_set_id: "capo_context.types.change_set_id.ChangeSetId"
    """<p>The change set to edit: the <code>changeSetId</code> that GetCurationProposal returns.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that the change set belongs to, by its ID or ARN. AWS Context authorizes the request on this agent context's ARN. If the change set belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>"""
    change_set_version: (
        "capo_context.types.change_set_version_integer.ChangeSetVersionInteger"
    )
    """<p>The change set version that you read with GetChangeSet. The edit applies only if it's still the latest version. Otherwise, the request fails with <code>ConflictException</code>.</p>"""
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry of the same request with the same token returns the change set's latest version without writing again, and the same token used for another change set or a different request returns a <code>ValidationException</code>.</p>"""
    operations_to_remove: (
        "capo_context.types.change_set_operation_list.ChangeSetOperationList"
    )
    """<p>Operations to remove, copied unchanged from <code>ListChangeSetOperations</code>. A retry must resend the same list with the same clientToken.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateChangeSetRequest) -> dict:
    out: dict = {}
    out["changeSetId"] = value["change_set_id"]
    out["agentContextId"] = value["agent_context_id"]
    out["changeSetVersion"] = value["change_set_version"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_context.types.change_set_operation_list

    out["operationsToRemove"] = (
        capo_context.types.change_set_operation_list.serialize_cbor(
            value["operations_to_remove"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> UpdateChangeSetRequest:
    out: UpdateChangeSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("changeSetId") is not None:
        out["change_set_id"] = data["changeSetId"]
    else:
        out["change_set_id"] = ""
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("changeSetVersion") is not None:
        out["change_set_version"] = data["changeSetVersion"]
    else:
        out["change_set_version"] = 0
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("operationsToRemove") is not None:
        import capo_context.types.change_set_operation_list

        out["operations_to_remove"] = (
            capo_context.types.change_set_operation_list.deserialize_cbor(
                data["operationsToRemove"]
            )
        )
    else:
        out["operations_to_remove"] = []
    return out


def redact_sensitive(value: UpdateChangeSetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "operations_to_remove" in value:
        import capo_context.types.change_set_operation_list

        out["operations_to_remove"] = (
            capo_context.types.change_set_operation_list.redact_sensitive(
                value["operations_to_remove"]
            )
        )
    return out
