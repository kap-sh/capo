"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExecuteActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.action_payload
    import capo_iotsitewise.types.client_token
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.resolve_to
    import capo_iotsitewise.types.target_resource


class ExecuteActionRequest(TypedDict, closed=True):
    target_resource: "capo_iotsitewise.types.target_resource.TargetResource"
    """<p>The resource the action will be taken on.</p>"""
    action_definition_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the action definition.</p>"""
    action_payload: "capo_iotsitewise.types.action_payload.ActionPayload"
    """<p>The JSON payload of the action.</p>"""
    client_token: NotRequired["capo_iotsitewise.types.client_token.ClientToken"]
    """<p>A unique case-sensitive identifier that you can provide to ensure the idempotency of the request. Don't reuse this client token if a new idempotent request is required.</p>"""
    resolve_to: NotRequired["capo_iotsitewise.types.resolve_to.ResolveTo"]
    """<p>The detailed resource this action resolves to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExecuteActionRequest) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.target_resource

    out["targetResource"] = capo_iotsitewise.types.target_resource._serialize_json(
        value["target_resource"]
    )
    out["actionDefinitionId"] = value["action_definition_id"]
    import capo_iotsitewise.types.action_payload

    out["actionPayload"] = capo_iotsitewise.types.action_payload._serialize_json(
        value["action_payload"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "resolve_to" in value:
        import capo_iotsitewise.types.resolve_to

        out["resolveTo"] = capo_iotsitewise.types.resolve_to._serialize_json(
            value["resolve_to"]
        )
    return out
