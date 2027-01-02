"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CheckDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.check_description
    import capo_wellarchitected.types.check_failure_reason
    import capo_wellarchitected.types.check_id
    import capo_wellarchitected.types.check_name
    import capo_wellarchitected.types.check_provider
    import capo_wellarchitected.types.check_status
    import capo_wellarchitected.types.choice_id
    import capo_wellarchitected.types.flagged_resources
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.question_id


class CheckDetail(TypedDict, closed=True):
    id: NotRequired["capo_wellarchitected.types.check_id.CheckId"]
    """<p>Trusted Advisor check ID.</p>"""
    name: NotRequired["capo_wellarchitected.types.check_name.CheckName"]
    """<p>Trusted Advisor check name.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.check_description.CheckDescription"
    ]
    """<p>Trusted Advisor check description.</p>"""
    provider: NotRequired["capo_wellarchitected.types.check_provider.CheckProvider"]
    """<p>Provider of the check related to the best practice.</p>"""
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>Well-Architected Lens ARN associated to the check.</p>"""
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    choice_id: NotRequired["capo_wellarchitected.types.choice_id.ChoiceId"]
    status: NotRequired["capo_wellarchitected.types.check_status.CheckStatus"]
    """<p>Status associated to the check.</p>"""
    account_id: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    flagged_resources: NotRequired[
        "capo_wellarchitected.types.flagged_resources.FlaggedResources"
    ]
    """<p>Count of flagged resources associated to the check.</p>"""
    reason: NotRequired[
        "capo_wellarchitected.types.check_failure_reason.CheckFailureReason"
    ]
    """<p>Reason associated to the check.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the check was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CheckDetail:
    out: CheckDetail = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Provider") is not None:
        import capo_wellarchitected.types.check_provider

        out["provider"] = capo_wellarchitected.types.check_provider._deserialize_json(
            data["Provider"]
        )
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("ChoiceId") is not None:
        out["choice_id"] = data["ChoiceId"]
    if data.get("Status") is not None:
        import capo_wellarchitected.types.check_status

        out["status"] = capo_wellarchitected.types.check_status._deserialize_json(
            data["Status"]
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("FlaggedResources") is not None:
        out["flagged_resources"] = data["FlaggedResources"]
    if data.get("Reason") is not None:
        import capo_wellarchitected.types.check_failure_reason

        out["reason"] = (
            capo_wellarchitected.types.check_failure_reason._deserialize_json(
                data["Reason"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
