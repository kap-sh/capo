"""Generated from Smithy shape ``com.amazonaws.mediatailor#RecurringConsumption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__integer
    import capo_mediatailor.types.__list_of_avail_matching_criteria


class RecurringConsumption(TypedDict, closed=True):
    retrieved_ad_expiration_seconds: NotRequired[
        "capo_mediatailor.types.__integer.__integer"
    ]
    """<p>The number of seconds that an ad is available for insertion after it was prefetched.</p>"""
    avail_matching_criteria: NotRequired[
        "capo_mediatailor.types.__list_of_avail_matching_criteria.__listOfAvailMatchingCriteria"
    ]
    """<p>The configuration for the dynamic variables that determine which ad breaks that MediaTailor inserts prefetched ads in.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecurringConsumption) -> dict:
    out: dict = {}
    if "retrieved_ad_expiration_seconds" in value:
        out["RetrievedAdExpirationSeconds"] = value["retrieved_ad_expiration_seconds"]
    if "avail_matching_criteria" in value:
        import capo_mediatailor.types.__list_of_avail_matching_criteria

        out["AvailMatchingCriteria"] = (
            capo_mediatailor.types.__list_of_avail_matching_criteria._serialize_json(
                value["avail_matching_criteria"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RecurringConsumption:
    out: RecurringConsumption = {}  # type: ignore[typeddict-item]
    if data.get("RetrievedAdExpirationSeconds") is not None:
        out["retrieved_ad_expiration_seconds"] = data["RetrievedAdExpirationSeconds"]
    if data.get("AvailMatchingCriteria") is not None:
        import capo_mediatailor.types.__list_of_avail_matching_criteria

        out["avail_matching_criteria"] = (
            capo_mediatailor.types.__list_of_avail_matching_criteria._deserialize_json(
                data["AvailMatchingCriteria"]
            )
        )
    return out
