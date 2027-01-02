"""Generated from Smithy shape ``com.amazonaws.mailmanager#PolicyStatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.policy_statement

PolicyStatementList: TypeAlias = list[
    "capo_mailmanager.types.policy_statement.PolicyStatement"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PolicyStatementList) -> list:
    import capo_mailmanager.types.policy_statement

    out: list = []
    for item in value:
        out.append(
            capo_mailmanager.types.policy_statement._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> PolicyStatementList:
    import capo_mailmanager.types.policy_statement

    out: PolicyStatementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.policy_statement._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PolicyStatementList) -> list:
    import capo_mailmanager.types.policy_statement

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.policy_statement._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> PolicyStatementList:
    import capo_mailmanager.types.policy_statement

    out: PolicyStatementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.policy_statement._deserialize_cbor(item))
    return out
