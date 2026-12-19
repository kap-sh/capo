"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJobType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of job.</p>"""
DurableExecutionJobType: TypeAlias = Literal["StopDurableExecutionsByFunction",]


# --- restJson1 ser/de ---
def serialize_json(value: DurableExecutionJobType) -> str:
    return value


def deserialize_json(data: str) -> DurableExecutionJobType:
    return cast(DurableExecutionJobType, data)
