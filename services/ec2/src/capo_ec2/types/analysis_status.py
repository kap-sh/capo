"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AnalysisStatus: TypeAlias = Literal[
    "running",
    "succeeded",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AnalysisStatus:
    return cast(AnalysisStatus, text)


def _deserialize_ec2_query(el: Element) -> AnalysisStatus:
    return _from_ec2_query_text(el.text or "")
