"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_event_name
    import capo_devops_guru.types.recommendation_related_event_resources


class RecommendationRelatedEvent(TypedDict, closed=True):
    name: NotRequired[
        "capo_devops_guru.types.recommendation_related_event_name.RecommendationRelatedEventName"
    ]
    """<p> The name of the event. This corresponds to the <code>Name</code> field in an <code>Event</code> object. </p>"""
    resources: NotRequired[
        "capo_devops_guru.types.recommendation_related_event_resources.RecommendationRelatedEventResources"
    ]
    """<p> A <code>ResourceCollection</code> object that contains arrays of the names of Amazon Web Services CloudFormation stacks. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationRelatedEvent:
    out: RecommendationRelatedEvent = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Resources") is not None:
        import capo_devops_guru.types.recommendation_related_event_resources

        out["resources"] = (
            capo_devops_guru.types.recommendation_related_event_resources._deserialize_json(
                data["Resources"]
            )
        )
    return out
