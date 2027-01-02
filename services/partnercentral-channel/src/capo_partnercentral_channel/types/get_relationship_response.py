"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#GetRelationshipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.relationship_detail


class GetRelationshipResponse(TypedDict, closed=True):
    relationship_detail: NotRequired[
        "capo_partnercentral_channel.types.relationship_detail.RelationshipDetail"
    ]
    """<p>Details of the requested relationship.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRelationshipResponse:
    out: GetRelationshipResponse = {}  # type: ignore[typeddict-item]
    if data.get("relationshipDetail") is not None:
        import capo_partnercentral_channel.types.relationship_detail

        out["relationship_detail"] = (
            capo_partnercentral_channel.types.relationship_detail._deserialize_aws_json_1_0(
                data["relationshipDetail"]
            )
        )
    return out
