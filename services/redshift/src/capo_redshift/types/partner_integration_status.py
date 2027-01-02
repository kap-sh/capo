"""Generated from Smithy shape ``com.amazonaws.redshift#PartnerIntegrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

PartnerIntegrationStatus: TypeAlias = Literal[
    "Active",
    "Inactive",
    "RuntimeFailure",
    "ConnectionFailure",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PartnerIntegrationStatus) -> str:
    return value


def _from_query_text(text: str) -> PartnerIntegrationStatus:
    return cast(PartnerIntegrationStatus, text)


def _serialize_query(
    value: PartnerIntegrationStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PartnerIntegrationStatus:
    return _from_query_text(el.text or "")
