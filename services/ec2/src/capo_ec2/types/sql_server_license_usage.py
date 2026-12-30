"""Generated from Smithy shape ``com.amazonaws.ec2#SqlServerLicenseUsage``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SqlServerLicenseUsage: TypeAlias = Literal[
    "full",
    "waived",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SqlServerLicenseUsage:
    return cast(SqlServerLicenseUsage, text)


def deserialize_ec2_query(el: Element) -> SqlServerLicenseUsage:
    return from_ec2_query_text(el.text or "")
