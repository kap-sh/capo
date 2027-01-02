"""Generated from Smithy shape ``com.amazonaws.redshift#IdentityFederationValue``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

IdentityFederationValue: TypeAlias = Literal[
    "DEFAULT",
    "FEDERATED",
    "FEDERATED_WITH_GROUPS",
]


# --- awsQuery ser/de ---
def _to_query_text(value: IdentityFederationValue) -> str:
    return value


def _from_query_text(text: str) -> IdentityFederationValue:
    return cast(IdentityFederationValue, text)


def _serialize_query(
    value: IdentityFederationValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> IdentityFederationValue:
    return _from_query_text(el.text or "")
