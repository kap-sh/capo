"""Generated from Smithy shape ``com.amazonaws.securityagent#IamRoles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.service_role

IamRoles: TypeAlias = list["capo_securityagent.types.service_role.ServiceRole"]


# --- restJson1 ser/de ---
def _serialize_json(value: IamRoles) -> list:
    return list(value)


def _deserialize_json(data: list) -> IamRoles:
    return [item for item in data if item is not None]
