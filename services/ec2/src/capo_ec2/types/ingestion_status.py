"""Generated from Smithy shape ``com.amazonaws.ec2#IngestionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IngestionStatus: TypeAlias = Literal[
    "initial-ingestion-in-progress",
    "ingestion-complete",
    "ingestion-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IngestionStatus:
    return cast(IngestionStatus, text)


def _deserialize_ec2_query(el: Element) -> IngestionStatus:
    return _from_ec2_query_text(el.text or "")
