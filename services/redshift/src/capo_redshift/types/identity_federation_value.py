"""Generated from Smithy shape ``com.amazonaws.redshift#IdentityFederationValue``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

IdentityFederationValue: TypeAlias = Literal[
    "DEFAULT",
    "FEDERATED",
    "FEDERATED_WITH_GROUPS",
]


# --- awsQuery ser/de ---
def to_query_text(value: IdentityFederationValue) -> str:
    return value


def from_query_text(text: str) -> IdentityFederationValue:
    return cast(IdentityFederationValue, text)


def serialize_query(
    value: IdentityFederationValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> IdentityFederationValue:
    return from_query_text(el.text or "")
