"""Generated from Smithy shape ``com.amazonaws.endusermessaging#JobStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The processing status of an asynchronous job.</p>"""
JobStatus: TypeAlias = Literal[
    "SUCCESS",
    "PROCESSING",
    "FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobStatus) -> str:
    return value


def _deserialize_json(data: str) -> JobStatus:
    return cast(JobStatus, data)
