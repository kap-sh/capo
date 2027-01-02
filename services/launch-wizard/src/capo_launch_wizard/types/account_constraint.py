"""Generated from Smithy shape ``com.amazonaws.launchwizard#AccountConstraint``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_launch_wizard.errors import DeserializationError
from capo_launch_wizard.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_launch_wizard.types.delegated_admin_constraint
    import capo_launch_wizard.types.management_account_constraint


class AccountConstraintManagementAccountMember(TypedDict, closed=True):
    managementAccount: "capo_launch_wizard.types.management_account_constraint.ManagementAccountConstraint"


class AccountConstraintDelegatedAdminMember(TypedDict, closed=True):
    delegatedAdmin: (
        "capo_launch_wizard.types.delegated_admin_constraint.DelegatedAdminConstraint"
    )


AccountConstraint: TypeAlias = (
    AccountConstraintManagementAccountMember
    | AccountConstraintDelegatedAdminMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountConstraint:
    if data.get("managementAccount") is not None:
        import capo_launch_wizard.types.management_account_constraint

        return {
            "managementAccount": capo_launch_wizard.types.management_account_constraint._deserialize_json(
                data["managementAccount"]
            )
        }
    elif data.get("delegatedAdmin") is not None:
        import capo_launch_wizard.types.delegated_admin_constraint

        return {
            "delegatedAdmin": capo_launch_wizard.types.delegated_admin_constraint._deserialize_json(
                data["delegatedAdmin"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AccountConstraint: no recognized variant key")
