"""Generated from Smithy shape ``com.amazonaws.acm#InventoryHighestFindingSeverityGroupBy``."""

from typing import Literal, TypeAlias, cast

"""The second breakdown a HIGHEST_FINDING_SEVERITY aggregate can return. Values can be added; clients must accept values they do not know."""
InventoryHighestFindingSeverityGroupBy: TypeAlias = Literal["CERTIFICATE_TYPE",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryHighestFindingSeverityGroupBy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryHighestFindingSeverityGroupBy:
    return cast(InventoryHighestFindingSeverityGroupBy, data)
