"""Generated from Smithy shape ``com.amazonaws.accountaccess#EntitlementSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_account_access.errors import DeserializationError
from capo_account_access.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_account_access.types.principal_role_entitlement_summary


class EntitlementSummaryPrincipalRoleMember(TypedDict, closed=True):
    principalRole: "capo_account_access.types.principal_role_entitlement_summary.PrincipalRoleEntitlementSummary"


EntitlementSummary: TypeAlias = (
    EntitlementSummaryPrincipalRoleMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EntitlementSummary:
    if data.get("principalRole") is not None:
        import capo_account_access.types.principal_role_entitlement_summary

        return {
            "principalRole": capo_account_access.types.principal_role_entitlement_summary._deserialize_json(
                data["principalRole"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EntitlementSummary: no recognized variant key")
