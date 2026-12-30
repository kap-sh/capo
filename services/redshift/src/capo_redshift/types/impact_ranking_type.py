"""Generated from Smithy shape ``com.amazonaws.redshift#ImpactRankingType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ImpactRankingType: TypeAlias = Literal[
    "HIGH",
    "MEDIUM",
    "LOW",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ImpactRankingType:
    return cast(ImpactRankingType, text)


def deserialize_query(el: Element) -> ImpactRankingType:
    return from_query_text(el.text or "")
