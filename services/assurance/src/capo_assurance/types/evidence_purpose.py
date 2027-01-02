"""Generated from Smithy shape ``com.amazonaws.assurance#EvidencePurpose``."""

from typing import Literal, TypeAlias, cast

"""<p>What an evidence item is for, which determines whether it can support a control. You set the purpose when you add the evidence, and every later version keeps it. Your code should handle values that aren't listed.</p>"""
EvidencePurpose: TypeAlias = Literal[
    "CONTROL_EVIDENCE",
    "SCAN_EVIDENCE",
    "FRAMEWORK_SOURCE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvidencePurpose) -> str:
    return value


def _deserialize_cbor(data: str) -> EvidencePurpose:
    return cast(EvidencePurpose, data)
