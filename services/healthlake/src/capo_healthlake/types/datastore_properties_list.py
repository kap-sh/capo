"""Generated from Smithy shape ``com.amazonaws.healthlake#DatastorePropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_healthlake.types.datastore_properties

DatastorePropertiesList: TypeAlias = list[
    "capo_healthlake.types.datastore_properties.DatastoreProperties"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DatastorePropertiesList:
    import capo_healthlake.types.datastore_properties

    out: DatastorePropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_healthlake.types.datastore_properties._deserialize_aws_json_1_0(item)
        )
    return out
