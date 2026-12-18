"""Generated from Smithy shape ``com.amazonaws.securityir#SendFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.case_id
    import capo_security_ir.types.feedback_comment
    import capo_security_ir.types.result_id
    import capo_security_ir.types.usefulness_rating


class SendFeedbackRequest(TypedDict, closed=True):
    case_id: "capo_security_ir.types.case_id.CaseId"
    """<p>Required element that specifies the unique identifier of the case for which to submit feedback.</p>"""
    result_id: "capo_security_ir.types.result_id.ResultId"
    """<p>The unique identifier of the investigation result or action for which feedback is being provided.</p>"""
    usefulness: "capo_security_ir.types.usefulness_rating.UsefulnessRating"
    """<p>A rating indicating how useful the investigation result or action was. This helps improve future recommendations and investigation quality.</p>"""
    comment: NotRequired["capo_security_ir.types.feedback_comment.FeedbackComment"]
    """<p>Optional text feedback providing additional context or details about the usefulness rating. This can include specific suggestions for improvement or explanations of the rating.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SendFeedbackRequest) -> dict:
    out: dict = {}
    import capo_security_ir.types.usefulness_rating

    out["usefulness"] = capo_security_ir.types.usefulness_rating.serialize_json(
        value["usefulness"]
    )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out


def deserialize_json(data: dict) -> SendFeedbackRequest:
    out: SendFeedbackRequest = {}  # type: ignore[typeddict-item]
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    else:
        out["case_id"] = ""
    if data.get("resultId") is not None:
        out["result_id"] = data["resultId"]
    else:
        out["result_id"] = ""
    if data.get("usefulness") is not None:
        import capo_security_ir.types.usefulness_rating

        out["usefulness"] = capo_security_ir.types.usefulness_rating.deserialize_json(
            data["usefulness"]
        )
    else:
        import typing

        out["usefulness"] = typing.cast(
            "capo_security_ir.types.usefulness_rating.UsefulnessRating", ""
        )
    if data.get("comment") is not None:
        out["comment"] = data["comment"]
    return out
