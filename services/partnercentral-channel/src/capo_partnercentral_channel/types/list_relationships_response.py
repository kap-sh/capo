"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListRelationshipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.next_token
    import capo_partnercentral_channel.types.relationship_summaries


class ListRelationshipsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_partnercentral_channel.types.relationship_summaries.RelationshipSummaries"
    ]
    """<p>List of relationships matching the criteria.</p>"""
    next_token: NotRequired["capo_partnercentral_channel.types.next_token.NextToken"]
    """<p>Token for retrieving the next page of results, if available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListRelationshipsResponse:
    out: ListRelationshipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_partnercentral_channel.types.relationship_summaries

        out["items"] = (
            capo_partnercentral_channel.types.relationship_summaries._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
