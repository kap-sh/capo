"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MigrationAlertDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.migration_alert_detail

MigrationAlertDetails: TypeAlias = list[
    "capo_lex_model_building_service.types.migration_alert_detail.MigrationAlertDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MigrationAlertDetails:
    return [item for item in data if item is not None]
