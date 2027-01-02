"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ElasticGpuStatus: TypeAlias = Literal[
    "OK",
    "IMPAIRED",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ElasticGpuStatus:
    return cast(ElasticGpuStatus, text)


def _deserialize_ec2_query(el: Element) -> ElasticGpuStatus:
    return _from_ec2_query_text(el.text or "")
