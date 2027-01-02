"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UserJourneyChanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_reference_changes
    import capo_resiliencehubv2.types.string_change


class UserJourneyChanges(TypedDict, closed=True):
    journey_description: NotRequired[
        "capo_resiliencehubv2.types.string_change.StringChange"
    ]
    """<p>Changes to the user journey description.</p>"""
    associated_services: NotRequired[
        "capo_resiliencehubv2.types.service_reference_changes.ServiceReferenceChanges"
    ]
    """<p>Changes to the services associated with the user journey.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserJourneyChanges:
    out: UserJourneyChanges = {}  # type: ignore[typeddict-item]
    if data.get("journeyDescription") is not None:
        import capo_resiliencehubv2.types.string_change

        out["journey_description"] = (
            capo_resiliencehubv2.types.string_change._deserialize_json(
                data["journeyDescription"]
            )
        )
    if data.get("associatedServices") is not None:
        import capo_resiliencehubv2.types.service_reference_changes

        out["associated_services"] = (
            capo_resiliencehubv2.types.service_reference_changes._deserialize_json(
                data["associatedServices"]
            )
        )
    return out
