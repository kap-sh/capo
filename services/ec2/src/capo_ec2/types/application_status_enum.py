"""Generated from Smithy shape ``com.amazonaws.ec2#ApplicationStatusEnum``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ApplicationStatusEnum: TypeAlias = Literal[
    "ok",
    "impaired",
    "initializing",
    "insufficient-data",
    "not-applicable",
    "suppressed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ApplicationStatusEnum:
    return cast(ApplicationStatusEnum, text)


def _deserialize_ec2_query(el: Element) -> ApplicationStatusEnum:
    return _from_ec2_query_text(el.text or "")
