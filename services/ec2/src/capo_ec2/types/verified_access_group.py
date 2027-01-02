"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.verified_access_sse_specification_response


class VerifiedAccessGroup(TypedDict, closed=True):
    verified_access_group_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Verified Access group.</p>"""
    verified_access_instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access instance.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the Amazon Web Services Verified Access group.</p>"""
    owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account number that owns the group.</p>"""
    verified_access_group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the Verified Access group.</p>"""
    creation_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The creation time.</p>"""
    last_updated_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The last updated time.</p>"""
    deletion_time: NotRequired["capo_ec2.types.string.String"]
    """<p>The deletion time.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags.</p>"""
    sse_specification: NotRequired[
        "capo_ec2.types.verified_access_sse_specification_response.VerifiedAccessSseSpecificationResponse"
    ]
    """<p>The options in use for server side encryption.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessGroup:
    out: VerifiedAccessGroup = {}  # type: ignore[typeddict-item]
    child_verified_access_group_id = el.find("verifiedAccessGroupId")
    if child_verified_access_group_id is not None:
        out["verified_access_group_id"] = str(child_verified_access_group_id.text or "")
    child_verified_access_instance_id = el.find("verifiedAccessInstanceId")
    if child_verified_access_instance_id is not None:
        out["verified_access_instance_id"] = str(
            child_verified_access_instance_id.text or ""
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_owner = el.find("owner")
    if child_owner is not None:
        out["owner"] = str(child_owner.text or "")
    child_verified_access_group_arn = el.find("verifiedAccessGroupArn")
    if child_verified_access_group_arn is not None:
        out["verified_access_group_arn"] = str(
            child_verified_access_group_arn.text or ""
        )
    child_creation_time = el.find("creationTime")
    if child_creation_time is not None:
        out["creation_time"] = str(child_creation_time.text or "")
    child_last_updated_time = el.find("lastUpdatedTime")
    if child_last_updated_time is not None:
        out["last_updated_time"] = str(child_last_updated_time.text or "")
    child_deletion_time = el.find("deletionTime")
    if child_deletion_time is not None:
        out["deletion_time"] = str(child_deletion_time.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_sse_specification = el.find("sseSpecification")
    if child_sse_specification is not None:
        import capo_ec2.types.verified_access_sse_specification_response

        out["sse_specification"] = (
            capo_ec2.types.verified_access_sse_specification_response._deserialize_ec2_query(
                child_sse_specification
            )
        )
    return out
