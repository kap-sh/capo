"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetApplicationComponentStrategiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_component_id


class GetApplicationComponentStrategiesRequest(TypedDict, closed=True):
    application_component_id: "capo_migrationhubstrategy.types.application_component_id.ApplicationComponentId"
    """<p> The ID of the application component. The ID is unique within an AWS account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApplicationComponentStrategiesRequest) -> dict:
    out: dict = {}
    return out
