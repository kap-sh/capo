"""Generated from Smithy shape ``com.amazonaws.emr#SystemTableType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a system table: <code>JOB_RUNS</code> (job run history), <code>JOB_LIFECYCLE</code> (job run state changes), <code>SESSIONS</code> (session history), or <code>SESSION_LIFECYCLE</code> (session state changes).</p>"""
SystemTableType: TypeAlias = Literal[
    "JOB_RUNS",
    "JOB_LIFECYCLE",
    "SESSIONS",
    "SESSION_LIFECYCLE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTableType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SystemTableType:
    return cast(SystemTableType, data)
