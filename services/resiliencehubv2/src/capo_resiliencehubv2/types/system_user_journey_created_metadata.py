"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemUserJourneyCreatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_reference_list


class SystemUserJourneyCreatedMetadata(TypedDict, closed=True):
    user_journey_name: NotRequired["str"]
    """<p>The name of the created user journey.</p>"""
    associated_services: NotRequired[
        "capo_resiliencehubv2.types.service_reference_list.ServiceReferenceList"
    ]
    """<p>The services associated with the created user journey.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemUserJourneyCreatedMetadata:
    out: SystemUserJourneyCreatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("userJourneyName") is not None:
        out["user_journey_name"] = data["userJourneyName"]
    if data.get("associatedServices") is not None:
        import capo_resiliencehubv2.types.service_reference_list

        out["associated_services"] = (
            capo_resiliencehubv2.types.service_reference_list._deserialize_json(
                data["associatedServices"]
            )
        )
    return out
