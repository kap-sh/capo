"""Generated from Smithy shape ``com.amazonaws.glue#EnableAdditionalMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.jdbc_metadata_entry

EnableAdditionalMetadata: TypeAlias = list[
    "capo_glue.types.jdbc_metadata_entry.JdbcMetadataEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnableAdditionalMetadata) -> list:
    import capo_glue.types.jdbc_metadata_entry

    out: list = []
    for item in value:
        out.append(capo_glue.types.jdbc_metadata_entry._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EnableAdditionalMetadata:
    import capo_glue.types.jdbc_metadata_entry

    out: EnableAdditionalMetadata = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.jdbc_metadata_entry._deserialize_aws_json_1_1(item))
    return out
