"""Generated from Smithy shape ``com.amazonaws.s3tables#MigrationType``."""

from typing import Literal, TypeAlias, cast

MigrationType: TypeAlias = Literal[
    "start",
    "sync",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> MigrationType:
    return cast(MigrationType, data)
