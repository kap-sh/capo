"""Generated from Smithy shape ``com.amazonaws.redshift#UsageLimitFeatureType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

UsageLimitFeatureType: TypeAlias = Literal[
    "spectrum",
    "concurrency-scaling",
    "cross-region-datasharing",
    "extra-compute-for-automatic-optimization",
]


# --- awsQuery ser/de ---
def _to_query_text(value: UsageLimitFeatureType) -> str:
    return value


def _from_query_text(text: str) -> UsageLimitFeatureType:
    return cast(UsageLimitFeatureType, text)


def _serialize_query(
    value: UsageLimitFeatureType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> UsageLimitFeatureType:
    return _from_query_text(el.text or "")
