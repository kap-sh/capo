"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_association

DataRepositoryAssociations: TypeAlias = list[
    "capo_fsx.types.data_repository_association.DataRepositoryAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataRepositoryAssociations:
    import capo_fsx.types.data_repository_association

    out: DataRepositoryAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.data_repository_association._deserialize_aws_json_1_1(item)
        )
    return out
