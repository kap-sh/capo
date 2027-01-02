"""Generated from Smithy shape ``com.amazonaws.cloudformation#ProvisioningType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ProvisioningType: TypeAlias = Literal[
    "NON_PROVISIONABLE",
    "IMMUTABLE",
    "FULLY_MUTABLE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ProvisioningType) -> str:
    return value


def _from_query_text(text: str) -> ProvisioningType:
    return cast(ProvisioningType, text)


def _serialize_query(
    value: ProvisioningType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ProvisioningType:
    return _from_query_text(el.text or "")
