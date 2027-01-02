"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeTopicResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.custom_instructions
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_details
    import capo_quicksight.types.topic_id


class DescribeTopicResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    topic_id: NotRequired["capo_quicksight.types.topic_id.TopicId"]
    """<p>The ID of the topic that you want to describe. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    topic: NotRequired["capo_quicksight.types.topic_details.TopicDetails"]
    """<p>The definition of a topic.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    custom_instructions: NotRequired[
        "capo_quicksight.types.custom_instructions.CustomInstructions"
    ]
    """<p>Custom instructions for the topic.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTopicResponse:
    out: DescribeTopicResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    if data.get("Topic") is not None:
        import capo_quicksight.types.topic_details

        out["topic"] = capo_quicksight.types.topic_details._deserialize_json(
            data["Topic"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("CustomInstructions") is not None:
        import capo_quicksight.types.custom_instructions

        out["custom_instructions"] = (
            capo_quicksight.types.custom_instructions._deserialize_json(
                data["CustomInstructions"]
            )
        )
    return out


def _redact_sensitive(value: DescribeTopicResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "topic" in value:
        import capo_quicksight.types.topic_details

        out["topic"] = capo_quicksight.types.topic_details._redact_sensitive(
            value["topic"]
        )
    if "custom_instructions" in value:
        import capo_quicksight.types.custom_instructions

        out["custom_instructions"] = (
            capo_quicksight.types.custom_instructions._redact_sensitive(
                value["custom_instructions"]
            )
        )
    return out
