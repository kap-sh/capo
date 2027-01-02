"""Generated from Smithy shape ``com.amazonaws.mailmanager#Rules``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.rule

Rules: TypeAlias = list["capo_mailmanager.types.rule.Rule"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Rules) -> list:
    import capo_mailmanager.types.rule

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.rule._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> Rules:
    import capo_mailmanager.types.rule

    out: Rules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Rules) -> list:
    import capo_mailmanager.types.rule

    out: list = []
    for item in value:
        out.append(capo_mailmanager.types.rule._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Rules:
    import capo_mailmanager.types.rule

    out: Rules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.rule._deserialize_cbor(item))
    return out


def _redact_sensitive(value: Rules) -> list[Any]:
    import capo_mailmanager.types.rule

    return [capo_mailmanager.types.rule._redact_sensitive(item) for item in value]
