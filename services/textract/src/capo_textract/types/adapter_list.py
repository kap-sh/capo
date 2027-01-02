"""Generated from Smithy shape ``com.amazonaws.textract#AdapterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.adapter_overview

AdapterList: TypeAlias = list["capo_textract.types.adapter_overview.AdapterOverview"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AdapterList:
    import capo_textract.types.adapter_overview

    out: AdapterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.adapter_overview._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AdapterList:
    import capo_textract.types.adapter_overview

    out: AdapterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.adapter_overview._deserialize_cbor(item))
    return out
