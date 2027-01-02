"""Generated from Smithy shape ``com.amazonaws.ec2#PrincipalType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

PrincipalType: TypeAlias = Literal[
    "All",
    "Service",
    "OrganizationUnit",
    "Account",
    "User",
    "Role",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> PrincipalType:
    return cast(PrincipalType, text)


def _deserialize_ec2_query(el: Element) -> PrincipalType:
    return _from_ec2_query_text(el.text or "")
