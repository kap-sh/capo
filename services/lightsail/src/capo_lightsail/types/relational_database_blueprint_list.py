"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseBlueprintList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_blueprint

RelationalDatabaseBlueprintList: TypeAlias = list[
    "capo_lightsail.types.relational_database_blueprint.RelationalDatabaseBlueprint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelationalDatabaseBlueprintList:
    import capo_lightsail.types.relational_database_blueprint

    out: RelationalDatabaseBlueprintList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.relational_database_blueprint._deserialize_aws_json_1_1(
                item
            )
        )
    return out
