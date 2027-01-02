"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseBundleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_bundle

RelationalDatabaseBundleList: TypeAlias = list[
    "capo_lightsail.types.relational_database_bundle.RelationalDatabaseBundle"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelationalDatabaseBundleList:
    import capo_lightsail.types.relational_database_bundle

    out: RelationalDatabaseBundleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.relational_database_bundle._deserialize_aws_json_1_1(
                item
            )
        )
    return out
