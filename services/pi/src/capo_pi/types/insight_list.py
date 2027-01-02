"""Generated from Smithy shape ``com.amazonaws.pi#InsightList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.insight

InsightList: TypeAlias = list["capo_pi.types.insight.Insight"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InsightList:
    import capo_pi.types.insight

    out: InsightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.insight._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InsightList:
    import capo_pi.types.insight

    out: InsightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.insight._deserialize_cbor(item))
    return out


def _redact_sensitive(value: InsightList) -> list[Any]:
    import capo_pi.types.insight

    return [capo_pi.types.insight._redact_sensitive(item) for item in value]
