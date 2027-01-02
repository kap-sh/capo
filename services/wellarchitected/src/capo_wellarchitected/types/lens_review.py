"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensReview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.jira_selected_question_configuration
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.lens_status
    import capo_wellarchitected.types.lens_version
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_review_summaries
    import capo_wellarchitected.types.risk_counts
    import capo_wellarchitected.types.workload_profiles


class LensReview(TypedDict, closed=True):
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    lens_version: NotRequired["capo_wellarchitected.types.lens_version.LensVersion"]
    """<p>The version of the lens.</p>"""
    lens_name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]
    lens_status: NotRequired["capo_wellarchitected.types.lens_status.LensStatus"]
    """<p>The status of the lens.</p>"""
    pillar_review_summaries: NotRequired[
        "capo_wellarchitected.types.pillar_review_summaries.PillarReviewSummaries"
    ]
    jira_configuration: NotRequired[
        "capo_wellarchitected.types.jira_selected_question_configuration.JiraSelectedQuestionConfiguration"
    ]
    """<p>Jira configuration status of the Lens review.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the lens review was last updated.</p>"""
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    profiles: NotRequired[
        "capo_wellarchitected.types.workload_profiles.WorkloadProfiles"
    ]
    """<p>The profiles associated with the workload.</p>"""
    prioritized_risk_counts: NotRequired[
        "capo_wellarchitected.types.risk_counts.RiskCounts"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LensReview:
    out: LensReview = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("LensVersion") is not None:
        out["lens_version"] = data["LensVersion"]
    if data.get("LensName") is not None:
        out["lens_name"] = data["LensName"]
    if data.get("LensStatus") is not None:
        import capo_wellarchitected.types.lens_status

        out["lens_status"] = capo_wellarchitected.types.lens_status._deserialize_json(
            data["LensStatus"]
        )
    if data.get("PillarReviewSummaries") is not None:
        import capo_wellarchitected.types.pillar_review_summaries

        out["pillar_review_summaries"] = (
            capo_wellarchitected.types.pillar_review_summaries._deserialize_json(
                data["PillarReviewSummaries"]
            )
        )
    if data.get("JiraConfiguration") is not None:
        import capo_wellarchitected.types.jira_selected_question_configuration

        out["jira_configuration"] = (
            capo_wellarchitected.types.jira_selected_question_configuration._deserialize_json(
                data["JiraConfiguration"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Profiles") is not None:
        import capo_wellarchitected.types.workload_profiles

        out["profiles"] = (
            capo_wellarchitected.types.workload_profiles._deserialize_json(
                data["Profiles"]
            )
        )
    if data.get("PrioritizedRiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["prioritized_risk_counts"] = (
            capo_wellarchitected.types.risk_counts._deserialize_json(
                data["PrioritizedRiskCounts"]
            )
        )
    return out
