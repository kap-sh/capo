"""Generated from Smithy shape ``com.amazonaws.ec2#SummaryStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SummaryStatus: TypeAlias = Literal[
    "ok",
    "impaired",
    "insufficient-data",
    "not-applicable",
    "initializing",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SummaryStatus:
    return cast(SummaryStatus, text)


def _deserialize_ec2_query(el: Element) -> SummaryStatus:
    return _from_ec2_query_text(el.text or "")
