"""Generated from Smithy shape ``com.amazonaws.ssmincidents#Integrations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.integration

Integrations: TypeAlias = list["capo_ssm_incidents.types.integration.Integration"]


# --- restJson1 ser/de ---
def _serialize_json(value: Integrations) -> list:
    import capo_ssm_incidents.types.integration

    out: list = []
    for item in value:
        out.append(capo_ssm_incidents.types.integration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Integrations:
    import capo_ssm_incidents.types.integration

    out: Integrations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.integration._deserialize_json(item))
    return out
