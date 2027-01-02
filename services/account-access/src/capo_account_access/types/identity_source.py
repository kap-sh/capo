"""Generated from Smithy shape ``com.amazonaws.accountaccess#IdentitySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_account_access.errors import SerializationError
from capo_account_access.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_account_access.types.identity_center


class IdentitySourceIdentityCenterMember(TypedDict, closed=True):
    identityCenter: "capo_account_access.types.identity_center.IdentityCenter"


IdentitySource: TypeAlias = IdentitySourceIdentityCenterMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: IdentitySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentitySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identityCenter" in value:
        import capo_account_access.types.identity_center

        return {
            "identityCenter": capo_account_access.types.identity_center._serialize_json(
                value["identityCenter"]
            )
        }
    else:
        raise SerializationError("IdentitySource: no variant present")
