"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SearchEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_descriptions
    import capo_iotthingsgraph.types.next_token


class SearchEntitiesResponse(TypedDict, closed=True):
    descriptions: NotRequired[
        "capo_iotthingsgraph.types.entity_descriptions.EntityDescriptions"
    ]
    """<p>An array of descriptions for each entity returned in the search result.</p>"""
    next_token: NotRequired["capo_iotthingsgraph.types.next_token.NextToken"]
    """<p>The string to specify as <code>nextToken</code> when you request the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchEntitiesResponse:
    out: SearchEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("descriptions") is not None:
        import capo_iotthingsgraph.types.entity_descriptions

        out["descriptions"] = (
            capo_iotthingsgraph.types.entity_descriptions._deserialize_aws_json_1_1(
                data["descriptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
