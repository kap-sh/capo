"""Generated from Smithy shape ``com.amazonaws.dynamodb#WriteRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.delete_request
    import capo_dynamodb.types.put_request


class WriteRequest(TypedDict, closed=True):
    put_request: NotRequired["capo_dynamodb.types.put_request.PutRequest"]
    """<p>A request to perform a <code>PutItem</code> operation.</p>"""
    delete_request: NotRequired["capo_dynamodb.types.delete_request.DeleteRequest"]
    """<p>A request to perform a <code>DeleteItem</code> operation.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WriteRequest) -> dict:
    out: dict = {}
    if "put_request" in value:
        import capo_dynamodb.types.put_request

        out["PutRequest"] = capo_dynamodb.types.put_request._serialize_aws_json_1_0(
            value["put_request"]
        )
    if "delete_request" in value:
        import capo_dynamodb.types.delete_request

        out["DeleteRequest"] = (
            capo_dynamodb.types.delete_request._serialize_aws_json_1_0(
                value["delete_request"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> WriteRequest:
    out: WriteRequest = {}  # type: ignore[typeddict-item]
    if data.get("PutRequest") is not None:
        import capo_dynamodb.types.put_request

        out["put_request"] = capo_dynamodb.types.put_request._deserialize_aws_json_1_0(
            data["PutRequest"]
        )
    if data.get("DeleteRequest") is not None:
        import capo_dynamodb.types.delete_request

        out["delete_request"] = (
            capo_dynamodb.types.delete_request._deserialize_aws_json_1_0(
                data["DeleteRequest"]
            )
        )
    return out
