"""Generated from Smithy shape ``com.amazonaws.greengrass#AssociateServiceRoleToAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class AssociateServiceRoleToAccountRequest(TypedDict, closed=True):
    role_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the service role you wish to associate with your account."""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateServiceRoleToAccountRequest) -> dict:
    out: dict = {}
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    return out
