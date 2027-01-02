"""Generated from Smithy shape ``com.amazonaws.ec2#ApplicationStatusCheckEnum``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ApplicationStatusCheckEnum: TypeAlias = Literal[
    "passed",
    "failed",
    "initializing",
    "insufficient-data",
    "not-applicable",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ApplicationStatusCheckEnum:
    return cast(ApplicationStatusCheckEnum, text)


def _deserialize_ec2_query(el: Element) -> ApplicationStatusCheckEnum:
    return _from_ec2_query_text(el.text or "")
