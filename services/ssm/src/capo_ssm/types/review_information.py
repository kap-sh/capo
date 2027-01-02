"""Generated from Smithy shape ``com.amazonaws.ssm#ReviewInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.date_time
    import capo_ssm.types.review_status
    import capo_ssm.types.reviewer


class ReviewInformation(TypedDict, closed=True):
    reviewed_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time that the reviewer took action on the document review request.</p>"""
    status: NotRequired["capo_ssm.types.review_status.ReviewStatus"]
    """<p>The current status of the document review request.</p>"""
    reviewer: NotRequired["capo_ssm.types.reviewer.Reviewer"]
    """<p>The reviewer assigned to take action on the document review request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReviewInformation:
    out: ReviewInformation = {}  # type: ignore[typeddict-item]
    if data.get("ReviewedTime") is not None:
        import capo_ssm.types.date_time

        out["reviewed_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["ReviewedTime"]
        )
    if data.get("Status") is not None:
        import capo_ssm.types.review_status

        out["status"] = capo_ssm.types.review_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Reviewer") is not None:
        out["reviewer"] = data["Reviewer"]
    return out
