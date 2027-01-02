"""Generated from Smithy shape ``com.amazonaws.fms#StatefulRuleGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.stateful_rule_group

StatefulRuleGroupList: TypeAlias = list[
    "capo_fms.types.stateful_rule_group.StatefulRuleGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatefulRuleGroupList:
    import capo_fms.types.stateful_rule_group

    out: StatefulRuleGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.stateful_rule_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StatefulRuleGroupList:
    import capo_fms.types.stateful_rule_group

    out: StatefulRuleGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.stateful_rule_group._deserialize_cbor(item))
    return out
