"""Generated from Smithy shape ``com.amazonaws.forecast#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.value

Values: TypeAlias = list["capo_forecast.types.value.Value"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Values) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Values:
    return [item for item in data if item is not None]
