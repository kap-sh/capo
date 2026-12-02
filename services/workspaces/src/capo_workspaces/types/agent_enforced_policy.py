"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicy``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id
    import capo_workspaces.types.enforced_policy_body
    import capo_workspaces.types.enforced_policy_name
    import capo_workspaces.types.resource_owner_type
    import capo_workspaces.types.timestamp


class AgentEnforcedPolicy(TypedDict, closed=True):
    id: "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
    """<p>The identifier of the agent-enforced policy.</p>"""
    name: "capo_workspaces.types.enforced_policy_name.EnforcedPolicyName"
    """<p>The name of the agent-enforced policy.</p>"""
    policy_body: "capo_workspaces.types.enforced_policy_body.EnforcedPolicyBody"
    """<p>Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long.</p>"""
    created_at: "capo_workspaces.types.timestamp.Timestamp"
    """<p>The time when the agent-enforced policy was created.</p>"""
    owner: "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
    """<p>The owner of the agent-enforced policy:</p> <ul> <li> <p> <code>SELF</code> – Your account owns the policy.</p> </li> <li> <p> <code>AMAZON</code> – Amazon owns the policy. You can use it, but you can't change or delete it.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentEnforcedPolicy) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    out["PolicyBody"] = value["policy_body"]
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
        value["created_at"]
    )
    import capo_workspaces.types.resource_owner_type

    out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_aws_json_1_1(
        value["owner"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AgentEnforcedPolicy:
    out: AgentEnforcedPolicy = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("PolicyBody") is not None:
        out["policy_body"] = data["PolicyBody"]
    else:
        out["policy_body"] = ""
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Owner") is not None:
        import capo_workspaces.types.resource_owner_type

        out["owner"] = (
            capo_workspaces.types.resource_owner_type.deserialize_aws_json_1_1(
                data["Owner"]
            )
        )
    else:
        import typing

        out["owner"] = typing.cast(
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType", ""
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentEnforcedPolicy) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    out["PolicyBody"] = value["policy_body"]
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_workspaces.types.resource_owner_type

    out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_cbor(
        value["owner"]
    )
    return out


def deserialize_cbor(data: dict) -> AgentEnforcedPolicy:
    out: AgentEnforcedPolicy = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("PolicyBody") is not None:
        out["policy_body"] = data["PolicyBody"]
    else:
        out["policy_body"] = ""
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Owner") is not None:
        import capo_workspaces.types.resource_owner_type

        out["owner"] = capo_workspaces.types.resource_owner_type.deserialize_cbor(
            data["Owner"]
        )
    else:
        import typing

        out["owner"] = typing.cast(
            "capo_workspaces.types.resource_owner_type.ResourceOwnerType", ""
        )
    return out


def redact_sensitive(value: AgentEnforcedPolicy) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policy_body" in value:
        out["policy_body"] = "*** Sensitive Data Redacted ***"
    return out
