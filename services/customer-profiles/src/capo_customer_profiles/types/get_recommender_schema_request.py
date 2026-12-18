"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetRecommenderSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class GetRecommenderSchemaRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    recommender_schema_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the recommender schema to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRecommenderSchemaRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRecommenderSchemaRequest:
    out: GetRecommenderSchemaRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("RecommenderSchemaName") is not None:
        out["recommender_schema_name"] = data["RecommenderSchemaName"]
    else:
        out["recommender_schema_name"] = ""
    return out
