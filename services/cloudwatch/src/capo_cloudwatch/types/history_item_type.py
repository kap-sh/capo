"""Generated from Smithy shape ``com.amazonaws.cloudwatch#HistoryItemType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

HistoryItemType: TypeAlias = Literal[
    "ConfigurationUpdate",
    "StateUpdate",
    "Action",
    "AlarmContributorStateUpdate",
    "AlarmContributorAction",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HistoryItemType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> HistoryItemType:
    return cast(HistoryItemType, data)


# --- awsQuery ser/de ---
def _to_query_text(value: HistoryItemType) -> str:
    return value


def _from_query_text(text: str) -> HistoryItemType:
    return cast(HistoryItemType, text)


def _serialize_query(
    value: HistoryItemType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> HistoryItemType:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HistoryItemType) -> str:
    return value


def _deserialize_cbor(data: str) -> HistoryItemType:
    return cast(HistoryItemType, data)
