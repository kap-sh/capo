"""Generated from Smithy shape ``com.amazonaws.qconnect#AssociationConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.association_configuration

AssociationConfigurationList: TypeAlias = list[
    "capo_qconnect.types.association_configuration.AssociationConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociationConfigurationList) -> list:
    import capo_qconnect.types.association_configuration

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.association_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AssociationConfigurationList:
    import capo_qconnect.types.association_configuration

    out: AssociationConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.association_configuration._deserialize_json(item)
        )
    return out
