"""Generated from Smithy shape ``com.amazonaws.dynamodb#DeleteGlobalSecondaryIndexAction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.index_name


class DeleteGlobalSecondaryIndexAction(TypedDict, closed=True):
    index_name: "capo_dynamodb.types.index_name.IndexName"
    """<p>The name of the global secondary index to be deleted.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteGlobalSecondaryIndexAction) -> dict:
    out: dict = {}
    out["IndexName"] = value["index_name"]
    return out
