"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemUserJourneyUpdatedMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.user_journey_changes


class SystemUserJourneyUpdatedMetadata(TypedDict, closed=True):
    user_journey_name: NotRequired["str"]
    """<p>The name of the updated user journey.</p>"""
    changes: NotRequired[
        "capo_resiliencehubv2.types.user_journey_changes.UserJourneyChanges"
    ]
    """<p>The changes made to the user journey.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemUserJourneyUpdatedMetadata:
    out: SystemUserJourneyUpdatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("userJourneyName") is not None:
        out["user_journey_name"] = data["userJourneyName"]
    if data.get("changes") is not None:
        import capo_resiliencehubv2.types.user_journey_changes

        out["changes"] = (
            capo_resiliencehubv2.types.user_journey_changes._deserialize_json(
                data["changes"]
            )
        )
    return out
