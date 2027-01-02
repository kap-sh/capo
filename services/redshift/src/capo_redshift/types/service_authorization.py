"""Generated from Smithy shape ``com.amazonaws.redshift#ServiceAuthorization``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ServiceAuthorization: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ServiceAuthorization) -> str:
    return value


def _from_query_text(text: str) -> ServiceAuthorization:
    return cast(ServiceAuthorization, text)


def _serialize_query(
    value: ServiceAuthorization, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ServiceAuthorization:
    return _from_query_text(el.text or "")
