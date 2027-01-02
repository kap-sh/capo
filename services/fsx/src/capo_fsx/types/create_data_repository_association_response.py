"""Generated from Smithy shape ``com.amazonaws.fsx#CreateDataRepositoryAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_association


class CreateDataRepositoryAssociationResponse(TypedDict, closed=True):
    association: NotRequired[
        "capo_fsx.types.data_repository_association.DataRepositoryAssociation"
    ]
    """<p>The response object returned after the data repository association is created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDataRepositoryAssociationResponse:
    out: CreateDataRepositoryAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Association") is not None:
        import capo_fsx.types.data_repository_association

        out["association"] = (
            capo_fsx.types.data_repository_association._deserialize_aws_json_1_1(
                data["Association"]
            )
        )
    return out
