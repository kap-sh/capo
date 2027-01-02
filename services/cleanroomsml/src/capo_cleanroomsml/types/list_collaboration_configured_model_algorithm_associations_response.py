"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ListCollaborationConfiguredModelAlgorithmAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_list
    import capo_cleanroomsml.types.next_token


class ListCollaborationConfiguredModelAlgorithmAssociationsResponse(
    TypedDict, closed=True
):
    next_token: NotRequired["capo_cleanroomsml.types.next_token.NextToken"]
    """<p>The token value used to access the next page of results.</p>"""
    collaboration_configured_model_algorithm_associations: "capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_list.CollaborationConfiguredModelAlgorithmAssociationList"
    """<p>The configured model algorithm associations that belong to this collaboration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ListCollaborationConfiguredModelAlgorithmAssociationsResponse:
    out: ListCollaborationConfiguredModelAlgorithmAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("collaborationConfiguredModelAlgorithmAssociations") is not None:
        import capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_list

        out["collaboration_configured_model_algorithm_associations"] = (
            capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_list._deserialize_json(
                data["collaborationConfiguredModelAlgorithmAssociations"]
            )
        )
    else:
        out["collaboration_configured_model_algorithm_associations"] = []
    return out
