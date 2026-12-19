"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of the account or of a vital. <code>HEALTHY</code> means that there is nothing to fix. <code>INFO</code> means that there are some opportunities to improve. <code>WARNING</code> means that the account needs attention. <code>INSUFFICIENT_DATA</code> means that Amazon SES has insufficient information to assess health. <code>DISABLED</code> is reserved.</p>"""
HealthStatus: TypeAlias = Literal[
    "HEALTHY",
    "INFO",
    "WARNING",
    "INSUFFICIENT_DATA",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: HealthStatus) -> str:
    return value


def deserialize_json(data: str) -> HealthStatus:
    return cast(HealthStatus, data)
