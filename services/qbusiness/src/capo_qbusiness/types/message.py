"""Generated from Smithy shape ``com.amazonaws.qbusiness#Message``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.action_execution
    import capo_qbusiness.types.action_review
    import capo_qbusiness.types.attachments_output
    import capo_qbusiness.types.message_body
    import capo_qbusiness.types.message_type
    import capo_qbusiness.types.source_attributions
    import capo_qbusiness.types.string
    import capo_qbusiness.types.timestamp


class Message(TypedDict, closed=True):
    message_id: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The identifier of the Amazon Q Business web experience message.</p>"""
    body: NotRequired["capo_qbusiness.types.message_body.MessageBody"]
    """<p>The content of the Amazon Q Business web experience message.</p>"""
    time: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp of the first Amazon Q Business web experience message.</p>"""
    type: NotRequired["capo_qbusiness.types.message_type.MessageType"]
    """<p>The type of Amazon Q Business message, whether <code>HUMAN</code> or <code>AI</code> generated.</p>"""
    attachments: NotRequired[
        "capo_qbusiness.types.attachments_output.AttachmentsOutput"
    ]
    """<p>A file directly uploaded into an Amazon Q Business web experience chat.</p>"""
    source_attribution: NotRequired[
        "capo_qbusiness.types.source_attributions.SourceAttributions"
    ]
    """<p>The source documents used to generate Amazon Q Business web experience message.</p>"""
    action_review: NotRequired["capo_qbusiness.types.action_review.ActionReview"]
    action_execution: NotRequired[
        "capo_qbusiness.types.action_execution.ActionExecution"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Message:
    out: Message = {}  # type: ignore[typeddict-item]
    if data.get("messageId") is not None:
        out["message_id"] = data["messageId"]
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("time") is not None:
        import capo_qbusiness.types.timestamp

        out["time"] = capo_qbusiness.types.timestamp._deserialize_json(data["time"])
    if data.get("type") is not None:
        import capo_qbusiness.types.message_type

        out["type"] = capo_qbusiness.types.message_type._deserialize_json(data["type"])
    if data.get("attachments") is not None:
        import capo_qbusiness.types.attachments_output

        out["attachments"] = capo_qbusiness.types.attachments_output._deserialize_json(
            data["attachments"]
        )
    if data.get("sourceAttribution") is not None:
        import capo_qbusiness.types.source_attributions

        out["source_attribution"] = (
            capo_qbusiness.types.source_attributions._deserialize_json(
                data["sourceAttribution"]
            )
        )
    if data.get("actionReview") is not None:
        import capo_qbusiness.types.action_review

        out["action_review"] = capo_qbusiness.types.action_review._deserialize_json(
            data["actionReview"]
        )
    if data.get("actionExecution") is not None:
        import capo_qbusiness.types.action_execution

        out["action_execution"] = (
            capo_qbusiness.types.action_execution._deserialize_json(
                data["actionExecution"]
            )
        )
    return out
