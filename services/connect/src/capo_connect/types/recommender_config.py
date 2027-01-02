"""Generated from Smithy shape ``com.amazonaws.connect#RecommenderConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.personalize_domain_name
    import capo_connect.types.recommender_context
    import capo_connect.types.recommender_name


class RecommenderConfig(TypedDict, closed=True):
    domain_name: "capo_connect.types.personalize_domain_name.PersonalizeDomainName"
    """<p>The name of the Amazon Personalize domain that hosts the recommender.</p>"""
    recommender_name: "capo_connect.types.recommender_name.RecommenderName"
    """<p>The name of the recommender used to generate the recommendations.</p>"""
    context: NotRequired["capo_connect.types.recommender_context.RecommenderContext"]
    """<p>A map of contextual key-value pairs supplied to the recommender to influence the recommendations returned.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecommenderConfig) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["RecommenderName"] = value["recommender_name"]
    if "context" in value:
        import capo_connect.types.recommender_context

        out["Context"] = capo_connect.types.recommender_context._serialize_json(
            value["context"]
        )
    return out
