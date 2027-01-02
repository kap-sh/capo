"""Generated from Smithy shape ``com.amazonaws.transcribe#SentimentValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sentiment_value

SentimentValueList: TypeAlias = list[
    "capo_transcribe.types.sentiment_value.SentimentValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SentimentValueList) -> list:
    import capo_transcribe.types.sentiment_value

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sentiment_value._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SentimentValueList:
    import capo_transcribe.types.sentiment_value

    out: SentimentValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.sentiment_value._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SentimentValueList) -> list:
    import capo_transcribe.types.sentiment_value

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sentiment_value._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> SentimentValueList:
    import capo_transcribe.types.sentiment_value

    out: SentimentValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sentiment_value._deserialize_cbor(item))
    return out
