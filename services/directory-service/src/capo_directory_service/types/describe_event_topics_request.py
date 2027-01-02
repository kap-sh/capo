"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeEventTopicsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.topic_names


class DescribeEventTopicsRequest(TypedDict, closed=True):
    directory_id: NotRequired["capo_directory_service.types.directory_id.DirectoryId"]
    """<p>The Directory ID for which to get the list of associated Amazon SNS topics. If this member is null, associations for all Directory IDs are returned.</p>"""
    topic_names: NotRequired["capo_directory_service.types.topic_names.TopicNames"]
    """<p>A list of Amazon SNS topic names for which to obtain the information. If this member is null, all associations for the specified Directory ID are returned.</p> <p>An empty list results in an <code>InvalidParameterException</code> being thrown.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeEventTopicsRequest) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    if "topic_names" in value:
        import capo_directory_service.types.topic_names

        out["TopicNames"] = (
            capo_directory_service.types.topic_names._serialize_aws_json_1_1(
                value["topic_names"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeEventTopicsRequest) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    if "topic_names" in value:
        import capo_directory_service.types.topic_names

        out["TopicNames"] = capo_directory_service.types.topic_names._serialize_cbor(
            value["topic_names"]
        )
    return out
