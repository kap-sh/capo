"""Generated from Smithy shape ``com.amazonaws.kendraranking#DocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra_ranking.types.document

DocumentList: TypeAlias = list["capo_kendra_ranking.types.document.Document"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DocumentList) -> list:
    import capo_kendra_ranking.types.document

    out: list = []
    for item in value:
        out.append(capo_kendra_ranking.types.document._serialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DocumentList) -> list:
    import capo_kendra_ranking.types.document

    out: list = []
    for item in value:
        out.append(capo_kendra_ranking.types.document._serialize_cbor(item))
    return out
