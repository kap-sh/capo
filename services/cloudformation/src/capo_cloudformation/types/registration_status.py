"""Generated from Smithy shape ``com.amazonaws.cloudformation#RegistrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

RegistrationStatus: TypeAlias = Literal[
    "COMPLETE",
    "IN_PROGRESS",
    "FAILED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: RegistrationStatus) -> str:
    return value


def _from_query_text(text: str) -> RegistrationStatus:
    return cast(RegistrationStatus, text)


def _serialize_query(
    value: RegistrationStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> RegistrationStatus:
    return _from_query_text(el.text or "")
