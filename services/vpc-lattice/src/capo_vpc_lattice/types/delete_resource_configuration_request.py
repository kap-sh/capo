"""Generated from Smithy shape ``com.amazonaws.vpclattice#DeleteResourceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_configuration_identifier


class DeleteResourceConfigurationRequest(TypedDict, closed=True):
    resource_configuration_identifier: "capo_vpc_lattice.types.resource_configuration_identifier.ResourceConfigurationIdentifier"
    """<p>The ID or ARN of the resource configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteResourceConfigurationRequest) -> dict:
    out: dict = {}
    return out
