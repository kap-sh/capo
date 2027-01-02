"""Generated from Smithy shape ``com.amazonaws.accountaccess#PrincipalFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_account_access.errors import SerializationError
from capo_account_access.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_account_access.types.identity_center_principal_filter


class PrincipalFilterIdentityCenterMember(TypedDict, closed=True):
    identityCenter: "capo_account_access.types.identity_center_principal_filter.IdentityCenterPrincipalFilter"


PrincipalFilter: TypeAlias = PrincipalFilterIdentityCenterMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrincipalFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identityCenter" in value:
        import capo_account_access.types.identity_center_principal_filter

        return {
            "identityCenter": capo_account_access.types.identity_center_principal_filter._serialize_json(
                value["identityCenter"]
            )
        }
    else:
        raise SerializationError("PrincipalFilter: no variant present")
