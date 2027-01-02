"""Generated from Smithy shape ``com.amazonaws.redshift#AquaStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

AquaStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
    "applying",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AquaStatus:
    return cast(AquaStatus, text)


def _deserialize_query(el: Element) -> AquaStatus:
    return _from_query_text(el.text or "")
