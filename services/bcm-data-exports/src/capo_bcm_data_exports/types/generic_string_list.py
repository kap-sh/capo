"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#GenericStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.generic_string

GenericStringList: TypeAlias = list[
    "capo_bcm_data_exports.types.generic_string.GenericString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GenericStringList:
    return [item for item in data if item is not None]
