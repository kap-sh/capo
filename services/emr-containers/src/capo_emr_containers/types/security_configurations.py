"""Generated from Smithy shape ``com.amazonaws.emrcontainers#SecurityConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.security_configuration

SecurityConfigurations: TypeAlias = list[
    "capo_emr_containers.types.security_configuration.SecurityConfiguration"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SecurityConfigurations:
    import capo_emr_containers.types.security_configuration

    out: SecurityConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr_containers.types.security_configuration.deserialize_json(item)
        )
    return out
