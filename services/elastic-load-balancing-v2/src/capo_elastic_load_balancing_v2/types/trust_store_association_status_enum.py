"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TrustStoreAssociationStatusEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TrustStoreAssociationStatusEnum: TypeAlias = Literal[
    "active",
    "removed",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TrustStoreAssociationStatusEnum) -> str:
    return value


def _from_query_text(text: str) -> TrustStoreAssociationStatusEnum:
    return cast(TrustStoreAssociationStatusEnum, text)


def _serialize_query(
    value: TrustStoreAssociationStatusEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TrustStoreAssociationStatusEnum:
    return _from_query_text(el.text or "")
