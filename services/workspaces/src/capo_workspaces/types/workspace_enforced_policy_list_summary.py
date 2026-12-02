"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyListSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.enforced_policy_name
    import capo_workspaces.types.resource_owner_type
    import capo_workspaces.types.workspace_enforced_policy_id


class WorkspaceEnforcedPolicyListSummary(TypedDict, closed=True):
    id: "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    """<p>The identifier of the WorkSpace-enforced policy.</p>"""
    name: "capo_workspaces.types.enforced_policy_name.EnforcedPolicyName"
    """<p>The name of the WorkSpace-enforced policy.</p>"""
    owner: "capo_workspaces.types.resource_owner_type.ResourceOwnerType"
    """<p>The owner of the WorkSpace-enforced policy:</p> <ul> <li> <p> <code>SELF</code> – Your account owns the policy.</p> </li> <li> <p> <code>AMAZON</code> – Amazon owns the policy. You can use it, but you can't change or delete it.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyListSummary) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_workspaces.types.resource_owner_type

    out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_aws_json_1_1(
        value["owner"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceEnforcedPolicyListSummary:
    out: WorkspaceEnforcedPolicyListSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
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
def serialize_cbor(value: WorkspaceEnforcedPolicyListSummary) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_workspaces.types.resource_owner_type

    out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_cbor(
        value["owner"]
    )
    return out


def deserialize_cbor(data: dict) -> WorkspaceEnforcedPolicyListSummary:
    out: WorkspaceEnforcedPolicyListSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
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
