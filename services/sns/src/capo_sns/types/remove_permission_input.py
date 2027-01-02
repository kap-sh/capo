"""Generated from Smithy shape ``com.amazonaws.sns#RemovePermissionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.label
    import capo_sns.types.topic_arn


class RemovePermissionInput(TypedDict, closed=True):
    topic_arn: "capo_sns.types.topic_arn.topicARN"
    """<p>The ARN of the topic whose access control policy you wish to modify.</p>"""
    label: "capo_sns.types.label.label"
    """<p>The unique label of the statement you want to remove.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemovePermissionInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TopicArn", str(value["topic_arn"])))
    pairs.append((f"{key_prefix}Label", str(value["label"])))
