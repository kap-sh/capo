"""Generated from Smithy shape ``com.amazonaws.textract#UndetectedSignatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.undetected_signature

UndetectedSignatureList: TypeAlias = list[
    "capo_textract.types.undetected_signature.UndetectedSignature"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UndetectedSignatureList:
    import capo_textract.types.undetected_signature

    out: UndetectedSignatureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.undetected_signature._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UndetectedSignatureList:
    import capo_textract.types.undetected_signature

    out: UndetectedSignatureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.undetected_signature._deserialize_cbor(item))
    return out
