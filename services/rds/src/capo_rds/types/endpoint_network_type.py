"""Generated from Smithy shape ``com.amazonaws.rds#EndpointNetworkType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

EndpointNetworkType: TypeAlias = Literal[
    "IPV4",
    "IPV6",
    "DUAL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: EndpointNetworkType) -> str:
    return value


def _from_query_text(text: str) -> EndpointNetworkType:
    return cast(EndpointNetworkType, text)


def _serialize_query(
    value: EndpointNetworkType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> EndpointNetworkType:
    return _from_query_text(el.text or "")
