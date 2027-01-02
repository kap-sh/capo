"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.service_name

ServiceNames: TypeAlias = list["capo_devops_guru.types.service_name.ServiceName"]


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceNames) -> list:
    import capo_devops_guru.types.service_name

    out: list = []
    for item in value:
        out.append(capo_devops_guru.types.service_name._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ServiceNames:
    import capo_devops_guru.types.service_name

    out: ServiceNames = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.service_name._deserialize_json(item))
    return out
