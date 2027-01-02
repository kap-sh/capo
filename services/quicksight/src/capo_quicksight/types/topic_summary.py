"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.topic_id
    import capo_quicksight.types.topic_user_experience_version


class TopicSummary(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    topic_id: NotRequired["capo_quicksight.types.topic_id.TopicId"]
    """<p>The ID for the topic. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    name: NotRequired["capo_quicksight.types.resource_name.ResourceName"]
    """<p>The name of the topic.</p>"""
    user_experience_version: NotRequired[
        "capo_quicksight.types.topic_user_experience_version.TopicUserExperienceVersion"
    ]
    """<p>The user experience version of the topic.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicSummary:
    out: TopicSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("UserExperienceVersion") is not None:
        import capo_quicksight.types.topic_user_experience_version

        out["user_experience_version"] = (
            capo_quicksight.types.topic_user_experience_version._deserialize_json(
                data["UserExperienceVersion"]
            )
        )
    return out
