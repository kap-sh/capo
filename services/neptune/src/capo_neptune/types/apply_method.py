"""Generated from Smithy shape ``com.amazonaws.neptune#ApplyMethod``."""

from typing import Literal, TypeAlias, cast

from capo_neptune._protocol.xml import Element

ApplyMethod: TypeAlias = Literal[
    "immediate",
    "pending-reboot",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ApplyMethod) -> str:
    return value


def _from_query_text(text: str) -> ApplyMethod:
    return cast(ApplyMethod, text)


def _serialize_query(
    value: ApplyMethod, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ApplyMethod:
    return _from_query_text(el.text or "")
