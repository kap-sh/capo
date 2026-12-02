"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspaceEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.enforced_policy_body
    import capo_workspaces.types.enforced_policy_name
    import capo_workspaces.types.idempotency_token
    import capo_workspaces.types.tag_list


class CreateWorkspaceEnforcedPolicyRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_workspaces.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another WorkSpace-enforced policy.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the policy created with this token, the operation returns <code>ConflictException</code>.</p>"""
    name: "capo_workspaces.types.enforced_policy_name.EnforcedPolicyName"
    """<p>The name of the WorkSpace-enforced policy.</p>"""
    policy_body: "capo_workspaces.types.enforced_policy_body.EnforcedPolicyBody"
    """<p>Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long and can't contain control characters other than tab, line feed, and carriage return.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags to add to the WorkSpace-enforced policy. Each tag key can appear only once.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    out["PolicyBody"] = value["policy_body"]
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateWorkspaceEnforcedPolicyRequest:
    out: CreateWorkspaceEnforcedPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("PolicyBody") is not None:
        out["policy_body"] = data["PolicyBody"]
    else:
        out["policy_body"] = ""
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    out["PolicyBody"] = value["policy_body"]
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateWorkspaceEnforcedPolicyRequest:
    out: CreateWorkspaceEnforcedPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("PolicyBody") is not None:
        out["policy_body"] = data["PolicyBody"]
    else:
        out["policy_body"] = ""
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_cbor(data["Tags"])
    return out


def redact_sensitive(value: CreateWorkspaceEnforcedPolicyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policy_body" in value:
        out["policy_body"] = "*** Sensitive Data Redacted ***"
    return out
