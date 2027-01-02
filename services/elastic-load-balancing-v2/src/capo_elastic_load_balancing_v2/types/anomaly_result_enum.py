"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AnomalyResultEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

AnomalyResultEnum: TypeAlias = Literal[
    "anomalous",
    "normal",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AnomalyResultEnum:
    return cast(AnomalyResultEnum, text)


def _deserialize_query(el: Element) -> AnomalyResultEnum:
    return _from_query_text(el.text or "")
