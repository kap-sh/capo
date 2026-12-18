"""Generated from Smithy shape ``com.amazonaws.vpclattice#DeleteResourceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.resource_configuration_identifier


class DeleteResourceConfigurationRequest(TypedDict, closed=True):
    resource_configuration_identifier: "capo_vpc_lattice.types.resource_configuration_identifier.ResourceConfigurationIdentifier"
    """<p>The ID or ARN of the resource configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResourceConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResourceConfigurationRequest:
    out: DeleteResourceConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceConfigurationIdentifier") is not None:
        out["resource_configuration_identifier"] = data[
            "resourceConfigurationIdentifier"
        ]
    else:
        out["resource_configuration_identifier"] = ""
    return out
