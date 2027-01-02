"""Generated from Smithy shape ``com.amazonaws.personalize#SolutionVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.status
    import capo_personalize.types.training_mode
    import capo_personalize.types.training_type


class SolutionVersionSummary(TypedDict, closed=True):
    solution_version_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the solution version.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the solution version.</p> <p>A solution version can be in one of the following states:</p> <ul> <li> <p>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED</p> </li> </ul>"""
    training_mode: NotRequired["capo_personalize.types.training_mode.TrainingMode"]
    """<p>The scope of training to be performed when creating the solution version. A <code>FULL</code> training considers all of the data in your dataset group. An <code>UPDATE</code> processes only the data that has changed since the latest training. Only solution versions created with the User-Personalization recipe can use <code>UPDATE</code>. </p>"""
    training_type: NotRequired["capo_personalize.types.training_type.TrainingType"]
    """<p>Whether the solution version was created automatically or manually.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) that this version of a solution was created.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix time) that the solution version was last updated.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>If a solution version fails, the reason behind the failure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SolutionVersionSummary:
    out: SolutionVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("solutionVersionArn") is not None:
        out["solution_version_arn"] = data["solutionVersionArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("trainingMode") is not None:
        import capo_personalize.types.training_mode

        out["training_mode"] = (
            capo_personalize.types.training_mode._deserialize_aws_json_1_1(
                data["trainingMode"]
            )
        )
    if data.get("trainingType") is not None:
        import capo_personalize.types.training_type

        out["training_type"] = (
            capo_personalize.types.training_type._deserialize_aws_json_1_1(
                data["trainingType"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
