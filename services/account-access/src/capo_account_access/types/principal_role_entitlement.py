"""Generated from Smithy shape ``com.amazonaws.accountaccess#PrincipalRoleEntitlement``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_account_access.types.principal
    import capo_account_access.types.role_arn


class PrincipalRoleEntitlement(TypedDict, closed=True):
    principal: "capo_account_access.types.principal.Principal"
    """<p>The principal (user or group) that is granted access to assume the IAM role.</p>"""
    role_arn: "capo_account_access.types.role_arn.RoleArn"
    """<p>The ARN of the IAM role that the principal can assume.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalRoleEntitlement) -> dict:
    out: dict = {}
    import capo_account_access.types.principal

    out["principal"] = capo_account_access.types.principal._serialize_json(
        value["principal"]
    )
    out["roleArn"] = value["role_arn"]
    return out
