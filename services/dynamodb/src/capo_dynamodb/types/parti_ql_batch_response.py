"""Generated from Smithy shape ``com.amazonaws.dynamodb#PartiQLBatchResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.batch_statement_response

PartiQLBatchResponse: TypeAlias = list[
    "capo_dynamodb.types.batch_statement_response.BatchStatementResponse"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PartiQLBatchResponse:
    import capo_dynamodb.types.batch_statement_response

    out: PartiQLBatchResponse = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.batch_statement_response._deserialize_aws_json_1_0(item)
        )
    return out
