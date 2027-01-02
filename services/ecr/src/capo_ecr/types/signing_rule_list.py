"""Generated from Smithy shape ``com.amazonaws.ecr#SigningRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.signing_rule

SigningRuleList: TypeAlias = list["capo_ecr.types.signing_rule.SigningRule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SigningRuleList) -> list:
    import capo_ecr.types.signing_rule

    out: list = []
    for item in value:
        out.append(capo_ecr.types.signing_rule._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SigningRuleList:
    import capo_ecr.types.signing_rule

    out: SigningRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.signing_rule._deserialize_aws_json_1_1(item))
    return out
