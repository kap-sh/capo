"""Generated from Smithy shape ``com.amazonaws.ec2#SupportedAdditionalProcessorFeature``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SupportedAdditionalProcessorFeature: TypeAlias = Literal[
    "amd-sev-snp",
    "nested-virtualization",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SupportedAdditionalProcessorFeature:
    return cast(SupportedAdditionalProcessorFeature, text)


def _deserialize_ec2_query(el: Element) -> SupportedAdditionalProcessorFeature:
    return _from_ec2_query_text(el.text or "")
