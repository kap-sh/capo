"""Generated from Smithy shape ``com.amazonaws.inspector2#AssociateConfigurationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.associate_configuration_request

AssociateConfigurationRequestList: TypeAlias = list[
    "capo_inspector2.types.associate_configuration_request.AssociateConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateConfigurationRequestList) -> list:
    import capo_inspector2.types.associate_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.associate_configuration_request._serialize_json(item)
        )
    return out
