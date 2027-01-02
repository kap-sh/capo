"""Generated from Smithy shape ``com.amazonaws.cloudwatch#InsightRules``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.insight_rule

InsightRules: TypeAlias = list["capo_cloudwatch.types.insight_rule.InsightRule"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InsightRules:
    import capo_cloudwatch.types.insight_rule

    out: InsightRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.insight_rule._deserialize_aws_json_1_0(item))
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InsightRules:
    import capo_cloudwatch.types.insight_rule

    out: InsightRules = []
    for child in el.findall("member"):
        out.append(capo_cloudwatch.types.insight_rule._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> InsightRules:
    import capo_cloudwatch.types.insight_rule

    out: InsightRules = []
    for child in parent.findall(tag):
        out.append(capo_cloudwatch.types.insight_rule._deserialize_query(child))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InsightRules:
    import capo_cloudwatch.types.insight_rule

    out: InsightRules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch.types.insight_rule._deserialize_cbor(item))
    return out
