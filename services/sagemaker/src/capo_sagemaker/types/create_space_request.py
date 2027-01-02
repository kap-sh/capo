"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateSpaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.non_empty_string64
    import capo_sagemaker.types.ownership_settings
    import capo_sagemaker.types.space_name
    import capo_sagemaker.types.space_settings
    import capo_sagemaker.types.space_sharing_settings
    import capo_sagemaker.types.tag_list


class CreateSpaceRequest(TypedDict, closed=True):
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The ID of the associated domain.</p>"""
    space_name: NotRequired["capo_sagemaker.types.space_name.SpaceName"]
    """<p>The name of the space.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>Tags to associated with the space. Each tag consists of a key and an optional value. Tag keys must be unique for each resource. Tags are searchable using the <code>Search</code> API.</p>"""
    space_settings: NotRequired["capo_sagemaker.types.space_settings.SpaceSettings"]
    """<p>A collection of space settings.</p>"""
    ownership_settings: NotRequired[
        "capo_sagemaker.types.ownership_settings.OwnershipSettings"
    ]
    """<p>A collection of ownership settings.</p>"""
    space_sharing_settings: NotRequired[
        "capo_sagemaker.types.space_sharing_settings.SpaceSharingSettings"
    ]
    """<p>A collection of space sharing settings.</p>"""
    space_display_name: NotRequired[
        "capo_sagemaker.types.non_empty_string64.NonEmptyString64"
    ]
    """<p>The name of the space that appears in the SageMaker Studio UI.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateSpaceRequest) -> dict:
    out: dict = {}
    if "domain_id" in value:
        out["DomainId"] = value["domain_id"]
    if "space_name" in value:
        out["SpaceName"] = value["space_name"]
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    if "space_settings" in value:
        import capo_sagemaker.types.space_settings

        out["SpaceSettings"] = (
            capo_sagemaker.types.space_settings._serialize_aws_json_1_1(
                value["space_settings"]
            )
        )
    if "ownership_settings" in value:
        import capo_sagemaker.types.ownership_settings

        out["OwnershipSettings"] = (
            capo_sagemaker.types.ownership_settings._serialize_aws_json_1_1(
                value["ownership_settings"]
            )
        )
    if "space_sharing_settings" in value:
        import capo_sagemaker.types.space_sharing_settings

        out["SpaceSharingSettings"] = (
            capo_sagemaker.types.space_sharing_settings._serialize_aws_json_1_1(
                value["space_sharing_settings"]
            )
        )
    if "space_display_name" in value:
        out["SpaceDisplayName"] = value["space_display_name"]
    return out
