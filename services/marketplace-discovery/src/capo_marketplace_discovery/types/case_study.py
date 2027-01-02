"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#CaseStudy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study_id
    import capo_marketplace_discovery.types.case_study_resource_list
    import capo_marketplace_discovery.types.engagement_dates
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.nullable_string


class CaseStudy(TypedDict, closed=True):
    case_study_id: "capo_marketplace_discovery.types.case_study_id.CaseStudyId"
    """<p>The unique identifier of the case study.</p>"""
    case_study_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The case study name displayed to you.</p>"""
    short_description: (
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    )
    """<p>A brief value proposition for the case study.</p>"""
    engagement_dates: NotRequired[
        "capo_marketplace_discovery.types.engagement_dates.EngagementDates"
    ]
    """<p>The key implementation dates for the engagement.</p>"""
    challenge: NotRequired[
        "capo_marketplace_discovery.types.nullable_string.NullableString"
    ]
    """<p>The business challenge that the engagement addresses.</p>"""
    resolution: NotRequired[
        "capo_marketplace_discovery.types.nullable_string.NullableString"
    ]
    """<p>How the partner resolved the challenge.</p>"""
    implementation_approach: NotRequired[
        "capo_marketplace_discovery.types.nullable_string.NullableString"
    ]
    """<p>The implementation approach used for the engagement.</p>"""
    outcome: NotRequired[
        "capo_marketplace_discovery.types.nullable_string.NullableString"
    ]
    """<p>The results and outcomes achieved by the engagement.</p>"""
    resources: NotRequired[
        "capo_marketplace_discovery.types.case_study_resource_list.CaseStudyResourceList"
    ]
    """<p>Resources related to the case study.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CaseStudy:
    out: CaseStudy = {}  # type: ignore[typeddict-item]
    if data.get("caseStudyId") is not None:
        out["case_study_id"] = data["caseStudyId"]
    else:
        out["case_study_id"] = ""
    if data.get("caseStudyName") is not None:
        out["case_study_name"] = data["caseStudyName"]
    else:
        out["case_study_name"] = ""
    if data.get("shortDescription") is not None:
        out["short_description"] = data["shortDescription"]
    else:
        out["short_description"] = ""
    if data.get("engagementDates") is not None:
        import capo_marketplace_discovery.types.engagement_dates

        out["engagement_dates"] = (
            capo_marketplace_discovery.types.engagement_dates._deserialize_json(
                data["engagementDates"]
            )
        )
    if data.get("challenge") is not None:
        out["challenge"] = data["challenge"]
    if data.get("resolution") is not None:
        out["resolution"] = data["resolution"]
    if data.get("implementationApproach") is not None:
        out["implementation_approach"] = data["implementationApproach"]
    if data.get("outcome") is not None:
        out["outcome"] = data["outcome"]
    if data.get("resources") is not None:
        import capo_marketplace_discovery.types.case_study_resource_list

        out["resources"] = (
            capo_marketplace_discovery.types.case_study_resource_list._deserialize_json(
                data["resources"]
            )
        )
    return out
