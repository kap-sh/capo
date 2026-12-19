"""Generated from Smithy shape ``com.amazonaws.sesv2#HealthStatusReason``."""

from typing import Literal, TypeAlias, cast

"""<p>Why a vital has the status <code>INSUFFICIENT_DATA</code>. <code>PENDING</code> means that Amazon SES has not evaluated the account yet. <code>STALE</code> means that Amazon SES has no current evaluation of the vital that it can report. <code>NOT_APPLICABLE</code> means that no recommendation type applies to the account for the vital. <code>PROBATION</code> and <code>SHUTDOWN</code> are reserved.</p>"""
HealthStatusReason: TypeAlias = Literal[
    "PENDING",
    "STALE",
    "NOT_APPLICABLE",
    "PROBATION",
    "SHUTDOWN",
]


# --- restJson1 ser/de ---
def serialize_json(value: HealthStatusReason) -> str:
    return value


def deserialize_json(data: str) -> HealthStatusReason:
    return cast(HealthStatusReason, data)
