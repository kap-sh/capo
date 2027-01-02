"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ElasticGpuState: TypeAlias = Literal["ATTACHED",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ElasticGpuState:
    return cast(ElasticGpuState, text)


def _deserialize_ec2_query(el: Element) -> ElasticGpuState:
    return _from_ec2_query_text(el.text or "")
