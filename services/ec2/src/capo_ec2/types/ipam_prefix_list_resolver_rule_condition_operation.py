"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPrefixListResolverRuleConditionOperation``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IpamPrefixListResolverRuleConditionOperation: TypeAlias = Literal[
    "equals",
    "not-equals",
    "subnet-of",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: IpamPrefixListResolverRuleConditionOperation) -> str:
    return value


def _from_ec2_query_text(text: str) -> IpamPrefixListResolverRuleConditionOperation:
    return cast(IpamPrefixListResolverRuleConditionOperation, text)


def _serialize_ec2_query(
    value: IpamPrefixListResolverRuleConditionOperation,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> IpamPrefixListResolverRuleConditionOperation:
    return _from_ec2_query_text(el.text or "")
