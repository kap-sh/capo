"""Generated from Smithy shape ``com.amazonaws.glue#SearchResultItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.asset_description
    import capo_glue.types.asset_id
    import capo_glue.types.asset_name
    import capo_glue.types.asset_type_id
    import capo_glue.types.created_at
    import capo_glue.types.updated_at


class SearchResultItem(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.asset_id.AssetId"]
    """<p>The unique identifier of the matched asset.</p>"""
    name: NotRequired["capo_glue.types.asset_name.AssetName"]
    """<p>The name of the matched asset.</p>"""
    description: NotRequired["capo_glue.types.asset_description.AssetDescription"]
    """<p>The description of the matched asset.</p>"""
    created_at: NotRequired["capo_glue.types.created_at.CreatedAt"]
    """<p>The timestamp at which the matched asset was created.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the matched asset was last updated.</p>"""
    asset_type_id: NotRequired["capo_glue.types.asset_type_id.AssetTypeId"]
    """<p>The identifier of the asset type for the matched asset.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SearchResultItem) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "created_at" in value:
        import capo_glue.types.created_at

        out["CreatedAt"] = capo_glue.types.created_at.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_glue.types.updated_at

        out["UpdatedAt"] = capo_glue.types.updated_at.serialize_aws_json_1_1(
            value["updated_at"]
        )
    if "asset_type_id" in value:
        out["AssetTypeId"] = value["asset_type_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SearchResultItem:
    out: SearchResultItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_glue.types.created_at

        out["created_at"] = capo_glue.types.created_at.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("AssetTypeId") is not None:
        out["asset_type_id"] = data["AssetTypeId"]
    return out
