"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityControlParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.security_control_parameter

SecurityControlParametersList: TypeAlias = list[
    "capo_securityhub.types.security_control_parameter.SecurityControlParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityControlParametersList) -> list:
    import capo_securityhub.types.security_control_parameter

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.security_control_parameter._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> SecurityControlParametersList:
    import capo_securityhub.types.security_control_parameter

    out: SecurityControlParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.security_control_parameter._deserialize_json(item)
        )
    return out
