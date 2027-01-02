"""Generated from Smithy shape ``com.amazonaws.sqs#DeleteMessageBatchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sqs.types.delete_message_batch_request_entry_list
    import capo_sqs.types.string


class DeleteMessageBatchRequest(TypedDict, closed=True):
    queue_url: "capo_sqs.types.string.String"
    """<p>The URL of the Amazon SQS queue from which messages are deleted.</p> <p>Queue URLs and names are case-sensitive.</p>"""
    entries: "capo_sqs.types.delete_message_batch_request_entry_list.DeleteMessageBatchRequestEntryList"
    """<p>Lists the receipt handles for the messages to be deleted.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteMessageBatchRequest) -> dict:
    out: dict = {}
    out["QueueUrl"] = value["queue_url"]
    import capo_sqs.types.delete_message_batch_request_entry_list

    out["Entries"] = (
        capo_sqs.types.delete_message_batch_request_entry_list._serialize_aws_json_1_0(
            value["entries"]
        )
    )
    return out
