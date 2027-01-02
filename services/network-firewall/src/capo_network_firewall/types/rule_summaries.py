"""Generated from Smithy shape ``com.amazonaws.networkfirewall#RuleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.rule_summary

RuleSummaries: TypeAlias = list["capo_network_firewall.types.rule_summary.RuleSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RuleSummaries:
    import capo_network_firewall.types.rule_summary

    out: RuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.rule_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleSummaries:
    import capo_network_firewall.types.rule_summary

    out: RuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.rule_summary._deserialize_cbor(item))
    return out
