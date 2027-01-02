"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemServiceAssociatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.user_journey_name_list


class SystemServiceAssociatedMetadata(TypedDict, closed=True):
    service_name: NotRequired["str"]
    """<p>The name of the associated service.</p>"""
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    user_journeys: NotRequired[
        "capo_resiliencehubv2.types.user_journey_name_list.UserJourneyNameList"
    ]
    """<p>The user journeys linking the service to the system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemServiceAssociatedMetadata:
    out: SystemServiceAssociatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("userJourneys") is not None:
        import capo_resiliencehubv2.types.user_journey_name_list

        out["user_journeys"] = (
            capo_resiliencehubv2.types.user_journey_name_list._deserialize_json(
                data["userJourneys"]
            )
        )
    return out
