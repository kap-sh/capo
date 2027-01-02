"""Generated from Smithy shape ``com.amazonaws.ec2#ReportStatusType``."""

from typing import Literal, TypeAlias

ReportStatusType: TypeAlias = Literal[
    "ok",
    "impaired",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ReportStatusType) -> str:
    return value


def _serialize_ec2_query(
    value: ReportStatusType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
