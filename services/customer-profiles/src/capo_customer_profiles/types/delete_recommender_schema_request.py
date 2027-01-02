"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteRecommenderSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteRecommenderSchemaRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    recommender_schema_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the recommender schema to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRecommenderSchemaRequest) -> dict:
    out: dict = {}
    return out
