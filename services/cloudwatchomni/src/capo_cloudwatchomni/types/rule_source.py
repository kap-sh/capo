"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RuleSource``."""

from typing import Literal, TypeAlias, cast

"""The origin of a rule. Informational only; the rule's caseCriteria and gates apply regardless of source."""
RuleSource: TypeAlias = Literal[
    "FILE",
    "INLINE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleSource) -> str:
    return value


def _deserialize_cbor(data: str) -> RuleSource:
    return cast(RuleSource, data)
