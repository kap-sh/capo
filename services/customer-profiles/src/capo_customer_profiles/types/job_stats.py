"""Generated from Smithy shape ``com.amazonaws.customerprofiles#JobStats``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.long


class JobStats(TypedDict, closed=True):
    number_of_profiles_reviewed: "capo_customer_profiles.types.long.long"
    """<p>The number of profiles reviewed.</p>"""
    number_of_matches_found: "capo_customer_profiles.types.long.long"
    """<p>The number of matches found.</p>"""
    number_of_merges_done: "capo_customer_profiles.types.long.long"
    """<p>The number of merges completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobStats:
    out: JobStats = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfProfilesReviewed") is not None:
        out["number_of_profiles_reviewed"] = data["NumberOfProfilesReviewed"]
    else:
        out["number_of_profiles_reviewed"] = 0
    if data.get("NumberOfMatchesFound") is not None:
        out["number_of_matches_found"] = data["NumberOfMatchesFound"]
    else:
        out["number_of_matches_found"] = 0
    if data.get("NumberOfMergesDone") is not None:
        out["number_of_merges_done"] = data["NumberOfMergesDone"]
    else:
        out["number_of_merges_done"] = 0
    return out
