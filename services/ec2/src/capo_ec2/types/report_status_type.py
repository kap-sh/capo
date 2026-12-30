"""Generated from Smithy shape ``com.amazonaws.ec2#ReportStatusType``."""

from typing import Literal, TypeAlias

ReportStatusType: TypeAlias = Literal[
    "ok",
    "impaired",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: ReportStatusType) -> str:
    return value


def serialize_ec2_query(
    value: ReportStatusType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
