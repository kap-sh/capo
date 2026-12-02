"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContentRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.content_alternatives
    import capo_marketplace_catalog.types.content_recommendation_status
    import capo_marketplace_catalog.types.finding_list
    import capo_marketplace_catalog.types.follow_up_question_list


class ContentRecommendation(TypedDict, closed=True):
    status: "capo_marketplace_catalog.types.content_recommendation_status.ContentRecommendationStatus"
    """<p>The status of the recommendation. Valid values are:</p> <ul> <li> <p> <code>GENERATED</code> - The service proposed values for the field.</p> </li> <li> <p> <code>INSUFFICIENT_CONTEXT</code> - The service couldn't propose a value. The follow-up questions say what is missing.</p> </li> </ul>"""
    alternatives: (
        "capo_marketplace_catalog.types.content_alternatives.ContentAlternatives"
    )
    """<p>The proposed values for the field, in ranked order.</p>"""
    follow_up_questions: (
        "capo_marketplace_catalog.types.follow_up_question_list.FollowUpQuestionList"
    )
    """<p>Questions that you can answer to get a better recommendation. The list is empty if there are none.</p>"""
    findings: "capo_marketplace_catalog.types.finding_list.FindingList"
    """<p>The checklist of criteria for the field, in ranked order. It includes the criteria that the field passes and the criteria that it fails. The list is empty if there are none.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ContentRecommendation) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.content_recommendation_status

    out["Status"] = (
        capo_marketplace_catalog.types.content_recommendation_status.serialize_json(
            value["status"]
        )
    )
    import capo_marketplace_catalog.types.content_alternatives

    out["Alternatives"] = (
        capo_marketplace_catalog.types.content_alternatives.serialize_json(
            value["alternatives"]
        )
    )
    import capo_marketplace_catalog.types.follow_up_question_list

    out["FollowUpQuestions"] = (
        capo_marketplace_catalog.types.follow_up_question_list.serialize_json(
            value["follow_up_questions"]
        )
    )
    import capo_marketplace_catalog.types.finding_list

    out["Findings"] = capo_marketplace_catalog.types.finding_list.serialize_json(
        value["findings"]
    )
    return out


def deserialize_json(data: dict) -> ContentRecommendation:
    out: ContentRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_marketplace_catalog.types.content_recommendation_status

        out["status"] = (
            capo_marketplace_catalog.types.content_recommendation_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_marketplace_catalog.types.content_recommendation_status.ContentRecommendationStatus",
            "",
        )
    if data.get("Alternatives") is not None:
        import capo_marketplace_catalog.types.content_alternatives

        out["alternatives"] = (
            capo_marketplace_catalog.types.content_alternatives.deserialize_json(
                data["Alternatives"]
            )
        )
    else:
        out["alternatives"] = {"$unknown": {"name": ""}}
    if data.get("FollowUpQuestions") is not None:
        import capo_marketplace_catalog.types.follow_up_question_list

        out["follow_up_questions"] = (
            capo_marketplace_catalog.types.follow_up_question_list.deserialize_json(
                data["FollowUpQuestions"]
            )
        )
    else:
        out["follow_up_questions"] = []
    if data.get("Findings") is not None:
        import capo_marketplace_catalog.types.finding_list

        out["findings"] = capo_marketplace_catalog.types.finding_list.deserialize_json(
            data["Findings"]
        )
    else:
        out["findings"] = []
    return out
