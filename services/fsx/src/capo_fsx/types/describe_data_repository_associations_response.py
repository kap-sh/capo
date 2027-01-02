"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeDataRepositoryAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_associations
    import capo_fsx.types.next_token


class DescribeDataRepositoryAssociationsResponse(TypedDict, closed=True):
    associations: NotRequired[
        "capo_fsx.types.data_repository_associations.DataRepositoryAssociations"
    ]
    """<p>An array of one or more data repository association descriptions.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataRepositoryAssociationsResponse:
    out: DescribeDataRepositoryAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_fsx.types.data_repository_associations

        out["associations"] = (
            capo_fsx.types.data_repository_associations._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
