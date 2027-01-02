"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleActions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_action

RuleActions: TypeAlias = list["capo_mailmanager.types.rule_action.RuleAction"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleActions) -> list:
    import capo_mailmanager.types.rule_action

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.rule_action._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> RuleActions:
    import capo_mailmanager.types.rule_action

    out: RuleActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule_action._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleActions) -> list:
    import capo_mailmanager.types.rule_action

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.rule_action._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> RuleActions:
    import capo_mailmanager.types.rule_action

    out: RuleActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule_action._deserialize_cbor(item))
    return out


def _redact_sensitive(value: RuleActions) -> list[Any]:
    import capo_mailmanager.types.rule_action

    return [
        capo_mailmanager.types.rule_action._redact_sensitive(item) for item in value
    ]
