"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedDisplayName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.registry_record_display_name


class UpdatedDisplayName(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.registry_record_display_name.RegistryRecordDisplayName"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedDisplayName) -> dict:
    out: dict = {}
    if "optional_value" in value:
        out["optionalValue"] = value["optional_value"]
    return out
