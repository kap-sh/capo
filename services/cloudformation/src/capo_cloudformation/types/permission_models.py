"""Generated from Smithy shape ``com.amazonaws.cloudformation#PermissionModels``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

PermissionModels: TypeAlias = Literal[
    "SERVICE_MANAGED",
    "SELF_MANAGED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PermissionModels) -> str:
    return value


def _from_query_text(text: str) -> PermissionModels:
    return cast(PermissionModels, text)


def _serialize_query(
    value: PermissionModels, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PermissionModels:
    return _from_query_text(el.text or "")
