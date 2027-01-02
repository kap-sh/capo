"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetResourceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_configuration_identifier


class GetResourceConfigurationRequest(TypedDict, closed=True):
    resource_configuration_identifier: "capo_vpc_lattice.types.resource_configuration_identifier.ResourceConfigurationIdentifier"
    """<p>The ID of the resource configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourceConfigurationRequest) -> dict:
    out: dict = {}
    return out
