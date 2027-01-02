"""Generated from Smithy shape ``com.amazonaws.route53profiles#Profile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.account_id
    import capo_route53profiles.types.arn
    import capo_route53profiles.types.creator_request_id
    import capo_route53profiles.types.name
    import capo_route53profiles.types.profile_status
    import capo_route53profiles.types.resource_id
    import capo_route53profiles.types.rfc3339_timestamp
    import capo_route53profiles.types.share_status
    import capo_route53profiles.types.string


class Profile(TypedDict, closed=True):
    id: NotRequired["capo_route53profiles.types.resource_id.ResourceId"]
    """<p> ID of the Profile. </p>"""
    arn: NotRequired["capo_route53profiles.types.arn.Arn"]
    """<p> The Amazon Resource Name (ARN) of the Profile. </p>"""
    name: NotRequired["capo_route53profiles.types.name.Name"]
    """<p> Name of the Profile. </p>"""
    owner_id: NotRequired["capo_route53profiles.types.account_id.AccountId"]
    """<p> Amazon Web Services account ID of the Profile owner. </p>"""
    status: NotRequired["capo_route53profiles.types.profile_status.ProfileStatus"]
    """<p> The status for the Profile. </p>"""
    status_message: NotRequired["capo_route53profiles.types.string.String"]
    """<p> Status message that includes additiona information about the Profile. </p>"""
    share_status: NotRequired["capo_route53profiles.types.share_status.ShareStatus"]
    """<p> Sharing status for the Profile. </p>"""
    creation_time: NotRequired[
        "capo_route53profiles.types.rfc3339_timestamp.Rfc3339Timestamp"
    ]
    """<p> The date and time that the Profile was created, in Unix time format and Coordinated Universal Time (UTC). </p>"""
    modification_time: NotRequired[
        "capo_route53profiles.types.rfc3339_timestamp.Rfc3339Timestamp"
    ]
    """<p> The date and time that the Profile was modified, in Unix time format and Coordinated Universal Time (UTC). </p>"""
    client_token: NotRequired[
        "capo_route53profiles.types.creator_request_id.CreatorRequestId"
    ]
    """<p> The <code>ClientToken</code> value that was assigned when the Profile was created. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Profile:
    out: Profile = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("Status") is not None:
        import capo_route53profiles.types.profile_status

        out["status"] = capo_route53profiles.types.profile_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ShareStatus") is not None:
        import capo_route53profiles.types.share_status

        out["share_status"] = capo_route53profiles.types.share_status._deserialize_json(
            data["ShareStatus"]
        )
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
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
