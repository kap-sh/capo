"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_action_description
    import capo_sesv2.types.recommendation_action_reversibility
    import capo_sesv2.types.recommendation_action_status
    import capo_sesv2.types.recommendation_action_type


class RecommendationAction(TypedDict, closed=True):
    description: "capo_sesv2.types.recommendation_action_description.RecommendationActionDescription"
    """<p>A description of the proposed change.</p>"""
    action_type: "capo_sesv2.types.recommendation_action_type.RecommendationActionType"
    """<p>Amazon SES returns <code>SES_MANAGED</code> for changes it can make. <code>CUSTOMER_MANAGED</code> is reserved.</p>"""
    status: "capo_sesv2.types.recommendation_action_status.RecommendationActionStatus"
    """<p>The execution status of the action. Amazon SES returns <code>PENDING</code>, <code>IN_PROGRESS</code>, or <code>SUCCESS</code>. <code>FAILED</code> is reserved. <code>SUCCESS</code> means the action completed. The recommendation becomes <code>FIXED</code> when its success condition is met. The recommendation's status reflects its lifecycle, including any decision you record.</p>"""
    reversibility: NotRequired[
        "capo_sesv2.types.recommendation_action_reversibility.RecommendationActionReversibility"
    ]
    """<p>Whether the change itself is reversible. Undo through <code>UpdateRecommendation</code> is unavailable, including for actions marked <code>REVERSIBLE</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationAction) -> dict:
    out: dict = {}
    out["Description"] = value["description"]
    import capo_sesv2.types.recommendation_action_type

    out["ActionType"] = capo_sesv2.types.recommendation_action_type.serialize_json(
        value["action_type"]
    )
    import capo_sesv2.types.recommendation_action_status

    out["Status"] = capo_sesv2.types.recommendation_action_status.serialize_json(
        value["status"]
    )
    if "reversibility" in value:
        import capo_sesv2.types.recommendation_action_reversibility

        out["Reversibility"] = (
            capo_sesv2.types.recommendation_action_reversibility.serialize_json(
                value["reversibility"]
            )
        )
    return out


def deserialize_json(data: dict) -> RecommendationAction:
    out: RecommendationAction = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    else:
        out["description"] = ""
    if data.get("ActionType") is not None:
        import capo_sesv2.types.recommendation_action_type

        out["action_type"] = (
            capo_sesv2.types.recommendation_action_type.deserialize_json(
                data["ActionType"]
            )
        )
    else:
        import typing

        out["action_type"] = typing.cast(
            "capo_sesv2.types.recommendation_action_type.RecommendationActionType", ""
        )
    if data.get("Status") is not None:
        import capo_sesv2.types.recommendation_action_status

        out["status"] = capo_sesv2.types.recommendation_action_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_sesv2.types.recommendation_action_status.RecommendationActionStatus",
            "",
        )
    if data.get("Reversibility") is not None:
        import capo_sesv2.types.recommendation_action_reversibility

        out["reversibility"] = (
            capo_sesv2.types.recommendation_action_reversibility.deserialize_json(
                data["Reversibility"]
            )
        )
    return out
