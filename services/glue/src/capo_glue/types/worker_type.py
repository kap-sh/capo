"""Generated from Smithy shape ``com.amazonaws.glue#WorkerType``."""

from typing import Literal, TypeAlias, cast

WorkerType: TypeAlias = Literal[
    "Standard",
    "G.1X",
    "G.2X",
    "G.4X",
    "G.8X",
    "G.025X",
    "Z.2X",
    "G.12X",
    "G.16X",
    "R.1X",
    "R.2X",
    "R.4X",
    "R.8X",
    "G.1X.GRAVITON",
    "G.2X.GRAVITON",
    "G.4X.GRAVITON",
    "G.8X.GRAVITON",
    "G.12X.GRAVITON",
    "G.16X.GRAVITON",
    "R.1X.GRAVITON",
    "R.2X.GRAVITON",
    "R.4X.GRAVITON",
    "R.8X.GRAVITON",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkerType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> WorkerType:
    return cast(WorkerType, data)
