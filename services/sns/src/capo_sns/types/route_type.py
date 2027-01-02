"""Generated from Smithy shape ``com.amazonaws.sns#RouteType``."""

from typing import Literal, TypeAlias, cast

from capo_sns._protocol.xml import Element

"""Enum listing out all supported route types. The following enum values are supported. 1. Transactional : Non-marketing traffic 2. Promotional : Marketing 3. Premium : Premium routes for OTP delivery to the carriers"""
RouteType: TypeAlias = Literal[
    "Transactional",
    "Promotional",
    "Premium",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> RouteType:
    return cast(RouteType, text)


def _deserialize_query(el: Element) -> RouteType:
    return _from_query_text(el.text or "")
