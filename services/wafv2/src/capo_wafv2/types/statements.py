"""Generated from Smithy shape ``com.amazonaws.wafv2#Statements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.statement

Statements: TypeAlias = list["capo_wafv2.types.statement.Statement"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Statements) -> list:
    import capo_wafv2.types.statement

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.statement._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Statements:
    import capo_wafv2.types.statement

    out: Statements = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.statement._deserialize_aws_json_1_1(item))
    return out
