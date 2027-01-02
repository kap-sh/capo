"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MigrationAlerts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.migration_alert

MigrationAlerts: TypeAlias = list[
    "capo_lex_model_building_service.types.migration_alert.MigrationAlert"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MigrationAlerts:
    import capo_lex_model_building_service.types.migration_alert

    out: MigrationAlerts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.migration_alert._deserialize_json(
                item
            )
        )
    return out
