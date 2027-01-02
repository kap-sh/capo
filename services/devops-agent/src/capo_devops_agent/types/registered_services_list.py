"""Generated from Smithy shape ``com.amazonaws.devopsagent#RegisteredServicesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.registered_service

RegisteredServicesList: TypeAlias = list[
    "capo_devops_agent.types.registered_service.RegisteredService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegisteredServicesList:
    import capo_devops_agent.types.registered_service

    out: RegisteredServicesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.registered_service._deserialize_json(item))
    return out


def _redact_sensitive(value: RegisteredServicesList) -> list[Any]:
    import capo_devops_agent.types.registered_service

    return [
        capo_devops_agent.types.registered_service._redact_sensitive(item)
        for item in value
    ]
