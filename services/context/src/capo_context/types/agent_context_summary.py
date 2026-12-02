"""Generated from Smithy shape ``com.amazonaws.context#AgentContextSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.agent_context_arn_string
    import capo_context.types.agent_context_id
    import capo_context.types.agent_context_status
    import capo_context.types.resource_name
    import capo_context.types.user_defined_string
    import capo_context.types.workforce_sign_in_config


class AgentContextSummary(TypedDict, closed=True):
    id: "capo_context.types.agent_context_id.AgentContextId"
    """<p>The agent context's opaque ID.</p>"""
    arn: NotRequired[
        "capo_context.types.agent_context_arn_string.AgentContextArnString"
    ]
    """<p>The agent context's ARN.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>The agent context's friendly name.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>A human-readable description. Absent when none was set.</p>"""
    status: NotRequired["capo_context.types.agent_context_status.AgentContextStatus"]
    """<p>The agent context's lifecycle status.</p> <p>Valid values:</p> <ul> <li> <p> <code>CREATING</code> - The agent context is being created.</p> </li> <li> <p> <code>ACTIVE</code> - The agent context is ready to use.</p> </li> <li> <p> <code>UPDATING</code> - The agent context is being updated.</p> </li> <li> <p> <code>DELETING</code> - The agent context is being deleted.</p> </li> <li> <p> <code>FAILED</code> - The agent context failed.</p> </li> </ul>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the agent context was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the resource last changed. Equal to <code>createdAt</code> until the first update.</p>"""
    workforce_sign_in_config: NotRequired[
        "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
    ]
    """<p>How your employees sign in to this agent context's MCP server through your identity provider (workforce sign-in). <code>status</code> reads ENABLED while a sign-in URL is stored, DISABLED otherwise.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentContextSummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    if "arn" in value:
        out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "status" in value:
        import capo_context.types.agent_context_status

        out["status"] = capo_context.types.agent_context_status.serialize_cbor(
            value["status"]
        )
    if "created_at" in value:
        import capo_context.types._prelude.timestamp

        out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "workforce_sign_in_config" in value:
        import capo_context.types.workforce_sign_in_config

        out["workforceSignInConfig"] = (
            capo_context.types.workforce_sign_in_config.serialize_cbor(
                value["workforce_sign_in_config"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgentContextSummary:
    out: AgentContextSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_context.types.agent_context_status

        out["status"] = capo_context.types.agent_context_status.deserialize_cbor(
            data["status"]
        )
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("workforceSignInConfig") is not None:
        import capo_context.types.workforce_sign_in_config

        out["workforce_sign_in_config"] = (
            capo_context.types.workforce_sign_in_config.deserialize_cbor(
                data["workforceSignInConfig"]
            )
        )
    return out
