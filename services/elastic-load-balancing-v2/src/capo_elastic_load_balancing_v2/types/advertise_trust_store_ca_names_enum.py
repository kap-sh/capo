"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AdvertiseTrustStoreCaNamesEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

AdvertiseTrustStoreCaNamesEnum: TypeAlias = Literal[
    "on",
    "off",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AdvertiseTrustStoreCaNamesEnum) -> str:
    return value


def _from_query_text(text: str) -> AdvertiseTrustStoreCaNamesEnum:
    return cast(AdvertiseTrustStoreCaNamesEnum, text)


def _serialize_query(
    value: AdvertiseTrustStoreCaNamesEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AdvertiseTrustStoreCaNamesEnum:
    return _from_query_text(el.text or "")
