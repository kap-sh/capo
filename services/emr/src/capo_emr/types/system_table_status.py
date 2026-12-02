"""Generated from Smithy shape ``com.amazonaws.emr#SystemTableStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a system table for a platform: <code>DISABLED</code> (the platform doesn't have the table enabled), <code>PROVISIONING</code> (the table is being set up), <code>ACTIVE</code> (the table is ready), or <code>FAILED</code> (the table couldn't be set up; see <code>StatusReason</code>).</p>"""
SystemTableStatus: TypeAlias = Literal[
    "DISABLED",
    "PROVISIONING",
    "ACTIVE",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTableStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SystemTableStatus:
    return cast(SystemTableStatus, data)
