"""Generated from Smithy shape ``com.amazonaws.imagebuilder#InfrastructureConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.image_builder_arn
    import capo_imagebuilder.types.instance_profile_name_type
    import capo_imagebuilder.types.instance_type_list
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.placement
    import capo_imagebuilder.types.resource_name
    import capo_imagebuilder.types.resource_tag_map
    import capo_imagebuilder.types.tag_map


class InfrastructureConfigurationSummary(TypedDict, closed=True):
    arn: NotRequired["capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"]
    """<p>The Amazon Resource Name (ARN) of the infrastructure configuration.</p>"""
    name: NotRequired["capo_imagebuilder.types.resource_name.ResourceName"]
    """<p>The name of the infrastructure configuration.</p>"""
    description: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The description of the infrastructure configuration.</p>"""
    date_created: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The date on which the infrastructure configuration was created.</p>"""
    date_updated: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The date on which the infrastructure configuration was last updated.</p>"""
    resource_tags: NotRequired[
        "capo_imagebuilder.types.resource_tag_map.ResourceTagMap"
    ]
    """<p>The metadata tags assigned to the Amazon EC2 build and test instances that Image Builder launches during image creation.</p>"""
    tags: NotRequired["capo_imagebuilder.types.tag_map.TagMap"]
    """<p>The tags of the infrastructure configuration.</p>"""
    instance_types: NotRequired[
        "capo_imagebuilder.types.instance_type_list.InstanceTypeList"
    ]
    """<p>The instance types of the infrastructure configuration.</p>"""
    instance_profile_name: NotRequired[
        "capo_imagebuilder.types.instance_profile_name_type.InstanceProfileNameType"
    ]
    """<p>The instance profile of the infrastructure configuration.</p>"""
    placement: NotRequired["capo_imagebuilder.types.placement.Placement"]
    """<p>The instance placement settings that define where the build and test instances that Image Builder launches during image creation run. These settings don't affect instances that you launch from the output image.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InfrastructureConfigurationSummary:
    out: InfrastructureConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("dateCreated") is not None:
        out["date_created"] = data["dateCreated"]
    if data.get("dateUpdated") is not None:
        out["date_updated"] = data["dateUpdated"]
    if data.get("resourceTags") is not None:
        import capo_imagebuilder.types.resource_tag_map

        out["resource_tags"] = (
            capo_imagebuilder.types.resource_tag_map._deserialize_json(
                data["resourceTags"]
            )
        )
    if data.get("tags") is not None:
        import capo_imagebuilder.types.tag_map

        out["tags"] = capo_imagebuilder.types.tag_map._deserialize_json(data["tags"])
    if data.get("instanceTypes") is not None:
        import capo_imagebuilder.types.instance_type_list

        out["instance_types"] = (
            capo_imagebuilder.types.instance_type_list._deserialize_json(
                data["instanceTypes"]
            )
        )
    if data.get("instanceProfileName") is not None:
        out["instance_profile_name"] = data["instanceProfileName"]
    if data.get("placement") is not None:
        import capo_imagebuilder.types.placement

        out["placement"] = capo_imagebuilder.types.placement._deserialize_json(
            data["placement"]
        )
    return out
