"""Generated from Smithy shape ``com.amazonaws.cloudwatch#InsightRuleContributorKeyLabels``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.insight_rule_contributor_key_label

InsightRuleContributorKeyLabels: TypeAlias = list[
    "capo_cloudwatch.types.insight_rule_contributor_key_label.InsightRuleContributorKeyLabel"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InsightRuleContributorKeyLabels:
    return [item for item in data if item is not None]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> InsightRuleContributorKeyLabels:
    out: InsightRuleContributorKeyLabels = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> InsightRuleContributorKeyLabels:
    out: InsightRuleContributorKeyLabels = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InsightRuleContributorKeyLabels:
    return [item for item in data if item is not None]
