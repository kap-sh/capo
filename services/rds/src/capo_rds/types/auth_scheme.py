"""Generated from Smithy shape ``com.amazonaws.rds#AuthScheme``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

AuthScheme: TypeAlias = Literal["SECRETS",]


# --- awsQuery ser/de ---
def _to_query_text(value: AuthScheme) -> str:
    return value


def _from_query_text(text: str) -> AuthScheme:
    return cast(AuthScheme, text)


def _serialize_query(
    value: AuthScheme, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AuthScheme:
    return _from_query_text(el.text or "")
