"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_set

RuleSets: TypeAlias = list["capo_mailmanager.types.rule_set.RuleSet"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RuleSets:
    import capo_mailmanager.types.rule_set

    out: RuleSets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule_set._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleSets:
    import capo_mailmanager.types.rule_set

    out: RuleSets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule_set._deserialize_cbor(item))
    return out
