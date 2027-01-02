"""Generated from Smithy shape ``com.amazonaws.glue#CsvHeader``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.name_string

CsvHeader: TypeAlias = list["capo_glue.types.name_string.NameString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CsvHeader) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CsvHeader:
    return [item for item in data if item is not None]
