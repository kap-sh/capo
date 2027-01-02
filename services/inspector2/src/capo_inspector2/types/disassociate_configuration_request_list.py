"""Generated from Smithy shape ``com.amazonaws.inspector2#DisassociateConfigurationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.disassociate_configuration_request

DisassociateConfigurationRequestList: TypeAlias = list[
    "capo_inspector2.types.disassociate_configuration_request.DisassociateConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateConfigurationRequestList) -> list:
    import capo_inspector2.types.disassociate_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.disassociate_configuration_request._serialize_json(
                item
            )
        )
    return out
