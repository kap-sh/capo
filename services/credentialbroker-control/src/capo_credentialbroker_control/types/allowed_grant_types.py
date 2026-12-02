"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AllowedGrantTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.grant_type

AllowedGrantTypes: TypeAlias = list[
    "capo_credentialbroker_control.types.grant_type.GrantType"
]


# --- restJson1 ser/de ---
def serialize_json(value: AllowedGrantTypes) -> list:
    import capo_credentialbroker_control.types.grant_type

    out: list = []
    for item in value:
        out.append(capo_credentialbroker_control.types.grant_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> AllowedGrantTypes:
    import capo_credentialbroker_control.types.grant_type

    out: AllowedGrantTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_credentialbroker_control.types.grant_type.deserialize_json(item)
        )
    return out
