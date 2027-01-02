"""Generated from Smithy shape ``com.amazonaws.workspaces#IpRevokedRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.ip_rule

IpRevokedRuleList: TypeAlias = list["capo_workspaces.types.ip_rule.IpRule"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IpRevokedRuleList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IpRevokedRuleList) -> list:
    return list(value)
