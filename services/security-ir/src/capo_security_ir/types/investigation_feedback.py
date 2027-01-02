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
def _deserialize_json(data: dict) -> InvestigationFeedback:
    out: InvestigationFeedback = {}  # type: ignore[typeddict-item]
    if data.get("usefulness") is not None:
        import capo_security_ir.types.usefulness_rating

        out["usefulness"] = capo_security_ir.types.usefulness_rating._deserialize_json(
            data["usefulness"]
        )
    if data.get("comment") is not None:
        out["comment"] = data["comment"]
    if data.get("submittedAt") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["submitted_at"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["submittedAt"]
            )
        )
    return out
