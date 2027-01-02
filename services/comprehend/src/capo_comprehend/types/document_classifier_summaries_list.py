"""Generated from Smithy shape ``com.amazonaws.comprehend#DocumentClassifierSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.document_classifier_summary

DocumentClassifierSummariesList: TypeAlias = list[
    "capo_comprehend.types.document_classifier_summary.DocumentClassifierSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentClassifierSummariesList:
    import capo_comprehend.types.document_classifier_summary

    out: DocumentClassifierSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.document_classifier_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DocumentClassifierSummariesList:
    import capo_comprehend.types.document_classifier_summary

    out: DocumentClassifierSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.document_classifier_summary._deserialize_cbor(item)
        )
    return out
