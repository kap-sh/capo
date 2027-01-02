"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeImageAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.image_resource_association_list


class DescribeImageAssociationsResult(TypedDict, closed=True):
    associations: NotRequired[
        "capo_workspaces.types.image_resource_association_list.ImageResourceAssociationList"
    ]
    """<p>List of information about the specified associations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImageAssociationsResult:
    out: DescribeImageAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.image_resource_association_list

        out["associations"] = (
            capo_workspaces.types.image_resource_association_list._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeImageAssociationsResult:
    out: DescribeImageAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.image_resource_association_list

        out["associations"] = (
            capo_workspaces.types.image_resource_association_list._deserialize_cbor(
                data["Associations"]
            )
        )
    return out
