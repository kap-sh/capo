"""Generated from Smithy shape ``com.amazonaws.glue#ViewSubObjectVersionIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.table_version_id

ViewSubObjectVersionIdsList: TypeAlias = list[
    "capo_glue.types.table_version_id.TableVersionId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ViewSubObjectVersionIdsList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ViewSubObjectVersionIdsList:
    return [item for item in data if item is not None]
