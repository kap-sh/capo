"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.boolean
    import capo_ram.types.date_time
    import capo_ram.types.resource_share_association_status
    import capo_ram.types.resource_share_association_type
    import capo_ram.types.string


class ResourceShareAssociation(TypedDict, closed=True):
    resource_share_arn: NotRequired["capo_ram.types.string.String"]
    """<p>The <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of the resource share.</p>"""
    resource_share_name: NotRequired["capo_ram.types.string.String"]
    """<p>The name of the resource share.</p>"""
    associated_entity: NotRequired["capo_ram.types.string.String"]
    """<p>The associated entity. This can be either of the following:</p> <ul> <li> <p>For a resource association, this is the <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of the resource.</p> </li> <li> <p>For principal associations, this is one of the following:</p> <ul> <li> <p>The ID of an Amazon Web Services account</p> </li> <li> <p>The <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of an organization in Organizations</p> </li> <li> <p>The ARN of an organizational unit (OU) in Organizations</p> </li> <li> <p>The ARN of an IAM role</p> </li> <li> <p>The ARN of an IAM user</p> </li> </ul> </li> </ul>"""
    association_type: NotRequired[
        "capo_ram.types.resource_share_association_type.ResourceShareAssociationType"
    ]
    """<p>The type of entity included in this association.</p>"""
    status: NotRequired[
        "capo_ram.types.resource_share_association_status.ResourceShareAssociationStatus"
    ]
    """<p>The current status of the association.</p>"""
    status_message: NotRequired["capo_ram.types.string.String"]
    """<p>A message about the status of the association.</p>"""
    creation_time: NotRequired["capo_ram.types.date_time.DateTime"]
    """<p>The date and time when the association was created.</p>"""
    last_updated_time: NotRequired["capo_ram.types.date_time.DateTime"]
    """<p>The date and time when the association was last updated.</p>"""
    external: NotRequired["capo_ram.types.boolean.Boolean"]
    """<p>Indicates whether the principal belongs to the same organization in Organizations as the Amazon Web Services account that owns the resource share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceShareAssociation:
    out: ResourceShareAssociation = {}  # type: ignore[typeddict-item]
    if data.get("resourceShareArn") is not None:
        out["resource_share_arn"] = data["resourceShareArn"]
    if data.get("resourceShareName") is not None:
        out["resource_share_name"] = data["resourceShareName"]
    if data.get("associatedEntity") is not None:
        out["associated_entity"] = data["associatedEntity"]
    if data.get("associationType") is not None:
        import capo_ram.types.resource_share_association_type

        out["association_type"] = (
            capo_ram.types.resource_share_association_type._deserialize_json(
                data["associationType"]
            )
        )
    if data.get("status") is not None:
        import capo_ram.types.resource_share_association_status

        out["status"] = (
            capo_ram.types.resource_share_association_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("creationTime") is not None:
        import capo_ram.types.date_time

        out["creation_time"] = capo_ram.types.date_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdatedTime") is not None:
        import capo_ram.types.date_time

        out["last_updated_time"] = capo_ram.types.date_time._deserialize_json(
            data["lastUpdatedTime"]
        )
    if data.get("external") is not None:
        out["external"] = data["external"]
    return out
