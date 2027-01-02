"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentReviewerResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.document_reviewer_response_source

DocumentReviewerResponseList: TypeAlias = list[
    "capo_ssm.types.document_reviewer_response_source.DocumentReviewerResponseSource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DocumentReviewerResponseList:
    import capo_ssm.types.document_reviewer_response_source

    out: DocumentReviewerResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.document_reviewer_response_source._deserialize_aws_json_1_1(
                item
            )
        )
    return out
