"""Generated from Smithy shape ``com.amazonaws.iot#UpdateEventConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.event_configurations


class UpdateEventConfigurationsRequest(TypedDict, closed=True):
    event_configurations: NotRequired[
        "capo_iot.types.event_configurations.EventConfigurations"
    ]
    """<p>The new event configuration values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEventConfigurationsRequest) -> dict:
    out: dict = {}
    if "event_configurations" in value:
        import capo_iot.types.event_configurations

        out["eventConfigurations"] = (
            capo_iot.types.event_configurations._serialize_json(
                value["event_configurations"]
            )
        )
    return out
