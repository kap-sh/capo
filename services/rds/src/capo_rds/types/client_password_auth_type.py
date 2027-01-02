"""Generated from Smithy shape ``com.amazonaws.rds#ClientPasswordAuthType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ClientPasswordAuthType: TypeAlias = Literal[
    "MYSQL_NATIVE_PASSWORD",
    "MYSQL_CACHING_SHA2_PASSWORD",
    "POSTGRES_SCRAM_SHA_256",
    "POSTGRES_MD5",
    "SQL_SERVER_AUTHENTICATION",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ClientPasswordAuthType) -> str:
    return value


def _from_query_text(text: str) -> ClientPasswordAuthType:
    return cast(ClientPasswordAuthType, text)


def _serialize_query(
    value: ClientPasswordAuthType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ClientPasswordAuthType:
    return _from_query_text(el.text or "")
