"""Generated from Smithy shape ``com.amazonaws.customerprofiles#StartRecommenderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class StartRecommenderRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    recommender_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the recommender to start.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartRecommenderRequest) -> dict:
    out: dict = {}
    return out
