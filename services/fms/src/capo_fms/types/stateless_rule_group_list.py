"""Generated from Smithy shape ``com.amazonaws.fms#StatelessRuleGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.stateless_rule_group

StatelessRuleGroupList: TypeAlias = list[
    "capo_fms.types.stateless_rule_group.StatelessRuleGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatelessRuleGroupList:
    import capo_fms.types.stateless_rule_group

    out: StatelessRuleGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.stateless_rule_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StatelessRuleGroupList:
    import capo_fms.types.stateless_rule_group

    out: StatelessRuleGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.stateless_rule_group._deserialize_cbor(item))
    return out
