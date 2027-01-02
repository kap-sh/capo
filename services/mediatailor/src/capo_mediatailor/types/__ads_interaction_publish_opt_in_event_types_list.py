"""Generated from Smithy shape ``com.amazonaws.mediatailor#__adsInteractionPublishOptInEventTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.ads_interaction_publish_opt_in_event_type

__adsInteractionPublishOptInEventTypesList: TypeAlias = list[
    "capo_mediatailor.types.ads_interaction_publish_opt_in_event_type.AdsInteractionPublishOptInEventType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __adsInteractionPublishOptInEventTypesList) -> list:
    import capo_mediatailor.types.ads_interaction_publish_opt_in_event_type

    out: list = []
    for item in value:
        out.append(
            capo_mediatailor.types.ads_interaction_publish_opt_in_event_type._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> __adsInteractionPublishOptInEventTypesList:
    import capo_mediatailor.types.ads_interaction_publish_opt_in_event_type

    out: __adsInteractionPublishOptInEventTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediatailor.types.ads_interaction_publish_opt_in_event_type._deserialize_json(
                item
            )
        )
    return out
