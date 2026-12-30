"""Generated from Smithy shape ``com.amazonaws.accountaccess#Entitlement``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_account_access.errors import SerializationError
from capo_account_access.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_account_access.types.principal_role_entitlement


class EntitlementPrincipalRoleMember(TypedDict, closed=True):
    principalRole: (
        "capo_account_access.types.principal_role_entitlement.PrincipalRoleEntitlement"
    )


Entitlement: TypeAlias = EntitlementPrincipalRoleMember | UnknownUnionMember


# --- restJson1 ser/de ---
def serialize_json(value: Entitlement) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Entitlement: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "principalRole" in value:
        import capo_account_access.types.principal_role_entitlement

        return {
            "principalRole": capo_account_access.types.principal_role_entitlement.serialize_json(
                value["principalRole"]
            )
        }
    else:
        raise SerializationError("Entitlement: no variant present")
