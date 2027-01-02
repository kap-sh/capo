"""Generated from Smithy shape ``com.amazonaws.route53profiles#ProfileResourceAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.account_id
    import capo_route53profiles.types.arn
    import capo_route53profiles.types.name
    import capo_route53profiles.types.profile_status
    import capo_route53profiles.types.resource_id
    import capo_route53profiles.types.resource_properties
    import capo_route53profiles.types.rfc3339_timestamp
    import capo_route53profiles.types.string


class ProfileResourceAssociation(TypedDict, closed=True):
    id: NotRequired["capo_route53profiles.types.resource_id.ResourceId"]
    """<p> ID of the Profile resource association. </p>"""
    name: NotRequired["capo_route53profiles.types.name.Name"]
    """<p> Name of the Profile resource association. </p>"""
    owner_id: NotRequired["capo_route53profiles.types.account_id.AccountId"]
    """<p> Amazon Web Services account ID of the Profile resource association owner. </p>"""
    profile_id: NotRequired["capo_route53profiles.types.resource_id.ResourceId"]
    """<p> Profile ID of the Profile that the resources are associated with. </p>"""
    resource_arn: NotRequired["capo_route53profiles.types.arn.Arn"]
    """<p> The Amazon Resource Name (ARN) of the resource association. </p>"""
    resource_type: NotRequired["capo_route53profiles.types.string.String"]
    """<p> Resource type, such as a private hosted zone, interface VPC endpoint, Resolver query log configuration, or DNS Firewall rule group. </p>"""
    resource_properties: NotRequired[
        "capo_route53profiles.types.resource_properties.ResourceProperties"
    ]
    """<p> If the DNS resource is a DNS Firewall rule group, this indicates the priority. </p>"""
    status: NotRequired["capo_route53profiles.types.profile_status.ProfileStatus"]
    """<p> Status of the Profile resource association. </p>"""
    status_message: NotRequired["capo_route53profiles.types.string.String"]
    """<p> Additional information about the Profile resource association. </p>"""
    creation_time: NotRequired[
        "capo_route53profiles.types.rfc3339_timestamp.Rfc3339Timestamp"
    ]
    """<p> The date and time that the Profile resource association was created, in Unix time format and Coordinated Universal Time (UTC). </p>"""
    modification_time: NotRequired[
        "capo_route53profiles.types.rfc3339_timestamp.Rfc3339Timestamp"
    ]
    """<p> The date and time that the Profile resource association was modified, in Unix time format and Coordinated Universal Time (UTC). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileResourceAssociation:
    out: ProfileResourceAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ResourceProperties") is not None:
        out["resource_properties"] = data["ResourceProperties"]
    if data.get("Status") is not None:
        import capo_route53profiles.types.profile_status

        out["status"] = capo_route53profiles.types.profile_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("CreationTime") is not None:
        import capo_route53profiles.types.rfc3339_timestamp

        out["creation_time"] = (
            capo_route53profiles.types.rfc3339_timestamp._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("ModificationTime") is not None:
        import capo_route53profiles.types.rfc3339_timestamp

        out["modification_time"] = (
            capo_route53profiles.types.rfc3339_timestamp._deserialize_json(
                data["ModificationTime"]
            )
        )
    return out
