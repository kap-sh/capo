"""Generated from Smithy shape ``com.amazonaws.context#IamRoleAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.role_arn


class IamRoleAccess(TypedDict, closed=True):
    role_arn: "capo_context.types.role_arn.RoleArn"
    """<p>The IAM role that AWS Context assumes to read this connection's data source. The role must be in your account. AWS Context rejects a role in another account. It has the same format as <code>ingestionConfig.roleArn</code>. You must have <code>iam:PassRole</code> permission on the role to pass it to AWS Context. Otherwise, CreateConnection and UpdateConnection fail with <code>AccessDeniedException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IamRoleAccess) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    return out


def _deserialize_cbor(data: dict) -> IamRoleAccess:
    out: IamRoleAccess = {}  # type: ignore[typeddict-item]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    return out
