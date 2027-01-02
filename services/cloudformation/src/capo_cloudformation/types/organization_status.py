"""Generated from Smithy shape ``com.amazonaws.cloudformation#OrganizationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

OrganizationStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "DISABLED_PERMANENTLY",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> OrganizationStatus:
    return cast(OrganizationStatus, text)


def _deserialize_query(el: Element) -> OrganizationStatus:
    return _from_query_text(el.text or "")
