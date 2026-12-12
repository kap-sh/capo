"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#Categories``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.interaction_stage
    import capo_connect_contact_lens.types.matched_categories
    import capo_connect_contact_lens.types.matched_details


class Categories(TypedDict, closed=True):
    matched_categories: NotRequired[
        "capo_connect_contact_lens.types.matched_categories.MatchedCategories"
    ]
    """<p>The category rules that have been matched in the analyzed segment.</p>"""
    matched_details: NotRequired[
        "capo_connect_contact_lens.types.matched_details.MatchedDetails"
    ]
    """<p>The category rule that was matched and when it occurred in the transcript.</p>"""
    interaction_stage: NotRequired[
        "capo_connect_contact_lens.types.interaction_stage.InteractionStage"
    ]
    """<p>The stage of the contact in which the categories matched. The value is one of the following:</p> <ul> <li> <p> <code>AGENT_INTERACTION</code>: The part of the contact after an agent joins and before the contact disconnects or the agent starts after contact work (ACW).</p> </li> <li> <p> <code>AFTER_CONTACT_WORK</code>: After contact work (ACW), after the conversation with the agent ends.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: Categories) -> dict:
    out: dict = {}
    if "matched_categories" in value:
        import capo_connect_contact_lens.types.matched_categories

        out["MatchedCategories"] = (
            capo_connect_contact_lens.types.matched_categories.serialize_json(
                value["matched_categories"]
            )
        )
    if "matched_details" in value:
        import capo_connect_contact_lens.types.matched_details

        out["MatchedDetails"] = (
            capo_connect_contact_lens.types.matched_details.serialize_json(
                value["matched_details"]
            )
        )
    if "interaction_stage" in value:
        import capo_connect_contact_lens.types.interaction_stage

        out["InteractionStage"] = (
            capo_connect_contact_lens.types.interaction_stage.serialize_json(
                value["interaction_stage"]
            )
        )
    return out


def deserialize_json(data: dict) -> Categories:
    out: Categories = {}  # type: ignore[typeddict-item]
    if data.get("MatchedCategories") is not None:
        import capo_connect_contact_lens.types.matched_categories

        out["matched_categories"] = (
            capo_connect_contact_lens.types.matched_categories.deserialize_json(
                data["MatchedCategories"]
            )
        )
    if data.get("MatchedDetails") is not None:
        import capo_connect_contact_lens.types.matched_details

        out["matched_details"] = (
            capo_connect_contact_lens.types.matched_details.deserialize_json(
                data["MatchedDetails"]
            )
        )
    if data.get("InteractionStage") is not None:
        import capo_connect_contact_lens.types.interaction_stage

        out["interaction_stage"] = (
            capo_connect_contact_lens.types.interaction_stage.deserialize_json(
                data["InteractionStage"]
            )
        )
    return out
