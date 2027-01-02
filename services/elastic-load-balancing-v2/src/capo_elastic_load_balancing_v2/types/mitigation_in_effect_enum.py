"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#MitigationInEffectEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

MitigationInEffectEnum: TypeAlias = Literal[
    "yes",
    "no",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> MitigationInEffectEnum:
    return cast(MitigationInEffectEnum, text)


def _deserialize_query(el: Element) -> MitigationInEffectEnum:
    return _from_query_text(el.text or "")
