"""Generated from Smithy shape ``com.amazonaws.kendraranking#TitleTokensList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra_ranking.types.tokens

TitleTokensList: TypeAlias = list["capo_kendra_ranking.types.tokens.Tokens"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TitleTokensList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TitleTokensList) -> list:
    return list(value)
