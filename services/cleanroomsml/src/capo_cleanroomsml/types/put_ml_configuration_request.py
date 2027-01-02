"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#PutMLConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.ml_output_configuration
    import capo_cleanroomsml.types.uuid


class PutMLConfigurationRequest(TypedDict, closed=True):
    membership_identifier: "capo_cleanroomsml.types.uuid.UUID"
    """<p>The membership ID of the member that is being configured.</p>"""
    default_output_location: (
        "capo_cleanroomsml.types.ml_output_configuration.MLOutputConfiguration"
    )
    """<p>The default Amazon S3 location where ML output is stored for the specified member.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutMLConfigurationRequest) -> dict:
    out: dict = {}
    import capo_cleanroomsml.types.ml_output_configuration

    out["defaultOutputLocation"] = (
        capo_cleanroomsml.types.ml_output_configuration._serialize_json(
            value["default_output_location"]
        )
    )
    return out
