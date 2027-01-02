"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_event

RelationalDatabaseEventList: TypeAlias = list[
    "capo_lightsail.types.relational_database_event.RelationalDatabaseEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelationalDatabaseEventList:
    import capo_lightsail.types.relational_database_event

    out: RelationalDatabaseEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.relational_database_event._deserialize_aws_json_1_1(
                item
            )
        )
    return out
