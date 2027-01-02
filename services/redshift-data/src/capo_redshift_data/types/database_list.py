"""Generated from Smithy shape ``com.amazonaws.redshiftdata#DatabaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.string

DatabaseList: TypeAlias = list["capo_redshift_data.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatabaseList:
    return [item for item in data if item is not None]
