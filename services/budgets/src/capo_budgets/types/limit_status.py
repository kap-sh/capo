"""Generated from Smithy shape ``com.amazonaws.budgets#LimitStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether spend has reached its budget limit. Valid values are <code>WITHIN_LIMIT</code> and <code>LIMIT_REACHED</code>.</p>"""
LimitStatus: TypeAlias = Literal[
    "WITHIN_LIMIT",
    "LIMIT_REACHED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LimitStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> LimitStatus:
    return cast(LimitStatus, data)
