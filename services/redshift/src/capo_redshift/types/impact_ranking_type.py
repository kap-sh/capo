"""Generated from Smithy shape ``com.amazonaws.redshift#ImpactRankingType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ImpactRankingType: TypeAlias = Literal[
    "HIGH",
    "MEDIUM",
    "LOW",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ImpactRankingType:
    return cast(ImpactRankingType, text)


def _deserialize_query(el: Element) -> ImpactRankingType:
    return _from_query_text(el.text or "")
