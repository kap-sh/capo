"""Generated from Smithy shape ``com.amazonaws.ec2#RebootMigrationSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RebootMigrationSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RebootMigrationSupport:
    return cast(RebootMigrationSupport, text)


def _deserialize_ec2_query(el: Element) -> RebootMigrationSupport:
    return _from_ec2_query_text(el.text or "")
