"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AlarmMuteRuleStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

AlarmMuteRuleStatus: TypeAlias = Literal[
    "SCHEDULED",
    "ACTIVE",
    "EXPIRED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AlarmMuteRuleStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AlarmMuteRuleStatus:
    return cast(AlarmMuteRuleStatus, data)


# --- awsQuery ser/de ---
def _to_query_text(value: AlarmMuteRuleStatus) -> str:
    return value


def _from_query_text(text: str) -> AlarmMuteRuleStatus:
    return cast(AlarmMuteRuleStatus, text)


def _serialize_query(
    value: AlarmMuteRuleStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AlarmMuteRuleStatus:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlarmMuteRuleStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> AlarmMuteRuleStatus:
    return cast(AlarmMuteRuleStatus, data)
