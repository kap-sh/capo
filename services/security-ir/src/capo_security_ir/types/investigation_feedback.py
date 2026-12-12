"""Generated from Smithy shape ``com.amazonaws.securityir#InvestigationFeedback``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.feedback_comment
    import capo_security_ir.types.usefulness_rating


class InvestigationFeedback(TypedDict, closed=True):
    usefulness: NotRequired["capo_security_ir.types.usefulness_rating.UsefulnessRating"]
    """<p>A rating indicating how useful the investigation action was to the user.</p>"""
    comment: NotRequired["capo_security_ir.types.feedback_comment.FeedbackComment"]
    """<p>Optional text feedback providing additional details about the usefulness rating or suggestions for improvement.</p>"""
    submitted_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the feedback was submitted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InvestigationFeedback) -> dict:
    out: dict = {}
    if "usefulness" in value:
        import capo_security_ir.types.usefulness_rating

        out["usefulness"] = capo_security_ir.types.usefulness_rating.serialize_json(
            value["usefulness"]
        )
    if "comment" in value:
        out["comment"] = value["comment"]
    if "submitted_at" in value:
        import capo_security_ir.types._prelude.timestamp

        out["submittedAt"] = capo_security_ir.types._prelude.timestamp.serialize_json(
            value["submitted_at"]
        )
    return out


def deserialize_json(data: dict) -> InvestigationFeedback:
    out: InvestigationFeedback = {}  # type: ignore[typeddict-item]
    if data.get("usefulness") is not None:
        import capo_security_ir.types.usefulness_rating

        out["usefulness"] = capo_security_ir.types.usefulness_rating.deserialize_json(
            data["usefulness"]
        )
    if data.get("comment") is not None:
        out["comment"] = data["comment"]
    if data.get("submittedAt") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["submitted_at"] = (
            capo_security_ir.types._prelude.timestamp.deserialize_json(
                data["submittedAt"]
            )
        )
    return out
