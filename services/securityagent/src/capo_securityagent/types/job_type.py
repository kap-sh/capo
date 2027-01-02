"""Generated from Smithy shape ``com.amazonaws.securityagent#JobType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of pentest job execution.</p>"""
JobType: TypeAlias = Literal[
    "FULL",
    "REVALIDATION",
    "CICD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobType) -> str:
    return value


def _deserialize_json(data: str) -> JobType:
    return cast(JobType, data)
