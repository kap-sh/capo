"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ListMetadataTransferJobsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iottwinmaker.errors import SerializationError
from capo_iottwinmaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.metadata_transfer_job_state


class ListMetadataTransferJobsFilterWorkspaceIdMember(TypedDict, closed=True):
    workspaceId: "capo_iottwinmaker.types.id.Id"


class ListMetadataTransferJobsFilterStateMember(TypedDict, closed=True):
    state: (
        "capo_iottwinmaker.types.metadata_transfer_job_state.MetadataTransferJobState"
    )


ListMetadataTransferJobsFilter: TypeAlias = (
    ListMetadataTransferJobsFilterWorkspaceIdMember
    | ListMetadataTransferJobsFilterStateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ListMetadataTransferJobsFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListMetadataTransferJobsFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "workspaceId" in value:
        return {"workspaceId": value["workspaceId"]}
    elif "state" in value:
        return {"state": value["state"]}
    else:
        raise SerializationError("ListMetadataTransferJobsFilter: no variant present")
