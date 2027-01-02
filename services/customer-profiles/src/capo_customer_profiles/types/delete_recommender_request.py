"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteRecommenderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteRecommenderRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    recommender_name: "capo_customer_profiles.types.name.name"
    """<p>The recommender name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRecommenderRequest) -> dict:
    out: dict = {}
    return out
