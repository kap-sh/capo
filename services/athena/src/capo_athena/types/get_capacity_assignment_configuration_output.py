"""Generated from Smithy shape ``com.amazonaws.athena#GetCapacityAssignmentConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_athena.errors import DeserializationError

if TYPE_CHECKING:
    import capo_athena.types.capacity_assignment_configuration


class GetCapacityAssignmentConfigurationOutput(TypedDict, closed=True):
    capacity_assignment_configuration: "capo_athena.types.capacity_assignment_configuration.CapacityAssignmentConfiguration"
    """<p>The requested capacity assignment configuration for the specified capacity reservation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCapacityAssignmentConfigurationOutput:
    out: GetCapacityAssignmentConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("CapacityAssignmentConfiguration") is not None:
        import capo_athena.types.capacity_assignment_configuration

        out["capacity_assignment_configuration"] = (
            capo_athena.types.capacity_assignment_configuration._deserialize_json(
                data["CapacityAssignmentConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetCapacityAssignmentConfigurationOutput.capacity_assignment_configuration required"
        )
    return out
