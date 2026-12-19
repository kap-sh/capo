"""Generated from Smithy shape ``com.amazonaws.coda#DelegationDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn
    import capo_coda.types.account_id
    import capo_coda.types.delegation_acknowledgment_list
    import capo_coda.types.delegation_arn
    import capo_coda.types.delegation_status
    import capo_coda.types.delegation_target
    import capo_coda.types.description
    import capo_coda.types.package_arn
    import capo_coda.types.renewal_status
    import capo_coda.types.role_tag_map
    import capo_coda.types.tag_map
    import capo_coda.types.target_name
    import capo_coda.types.timestamp


class DelegationDetail(TypedDict, closed=True):
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation.</p>"""
    package_arn: "capo_coda.types.package_arn.PackageArn"
    """<p>The ARN of the delegated package.</p>"""
    target_account_id: "capo_coda.types.account_id.AccountId"
    """<p>The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's <code>Target</code>.</p>"""
    status: "capo_coda.types.delegation_status.DelegationStatus"
    """<p>The status of the delegation.</p>"""
    expires_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the delegation and its grants expire.</p>"""
    accepted_at: NotRequired["capo_coda.types.timestamp.Timestamp"]
    """<p>The date and time when the delegation was accepted.</p>"""
    revoked_at: NotRequired["capo_coda.types.timestamp.Timestamp"]
    """<p>The date and time when the delegation was revoked.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the delegation was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the delegation was last updated.</p>"""
    renewal_status: NotRequired["capo_coda.types.renewal_status.RenewalStatus"]
    """<p>The status of the delegation's most recent renewal. <code>Status</code> remains <code>ACCEPTED</code> throughout a renewal.</p>"""
    proposed_expires_at: NotRequired["capo_coda.types.timestamp.Timestamp"]
    """<p>The expiration date and time that the service provider most recently proposed in a renewal. The proposal is pending only while <code>RenewalStatus</code> is <code>PENDING_RENEWAL</code>. After a rejection, this member keeps the rejected value. After an acceptance, this member is removed and <code>ExpiresAt</code> has the accepted value.</p>"""
    default_access_group_arn: NotRequired[
        "capo_coda.types.access_group_arn.AccessGroupArn"
    ]
    """<p>The ARN of the access group that capability grants are associated with when the delegation is accepted. This member is returned only to the service provider that created the delegation.</p>"""
    target: "capo_coda.types.delegation_target.DelegationTarget"
    """<p>The target as the delegation was created: a single account, an entire organization, or specific organizational units (OUs).</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the delegation, set by the service provider. It is returned only to the service provider that created the delegation and cannot be changed after creation.</p>"""
    target_name: NotRequired["capo_coda.types.target_name.TargetName"]
    """<p>A label that the service provider assigns to the delegation's target, such as the customer's name. It is returned only to the service provider that created the delegation and cannot be changed after creation.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags attached to the delegation. This member is returned only to the service provider that created the delegation.</p>"""
    role_tags: NotRequired["capo_coda.types.role_tag_map.RoleTagMap"]
    """<p>The tags applied to the IAM roles provisioned in linked accounts.</p>"""
    acceptance_acknowledgments: NotRequired[
        "capo_coda.types.delegation_acknowledgment_list.DelegationAcknowledgmentList"
    ]
    """<p>The acknowledgments that the customer made when accepting the delegation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationDetail) -> dict:
    out: dict = {}
    out["DelegationArn"] = value["delegation_arn"]
    out["PackageArn"] = value["package_arn"]
    out["TargetAccountId"] = value["target_account_id"]
    import capo_coda.types.delegation_status

    out["Status"] = capo_coda.types.delegation_status.serialize_aws_json_1_0(
        value["status"]
    )
    import capo_coda.types.timestamp

    out["ExpiresAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["expires_at"]
    )
    if "accepted_at" in value:
        import capo_coda.types.timestamp

        out["AcceptedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
            value["accepted_at"]
        )
    if "revoked_at" in value:
        import capo_coda.types.timestamp

        out["RevokedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
            value["revoked_at"]
        )
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    if "renewal_status" in value:
        import capo_coda.types.renewal_status

        out["RenewalStatus"] = capo_coda.types.renewal_status.serialize_aws_json_1_0(
            value["renewal_status"]
        )
    if "proposed_expires_at" in value:
        import capo_coda.types.timestamp

        out["ProposedExpiresAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
            value["proposed_expires_at"]
        )
    if "default_access_group_arn" in value:
        out["DefaultAccessGroupArn"] = value["default_access_group_arn"]
    import capo_coda.types.delegation_target

    out["Target"] = capo_coda.types.delegation_target.serialize_aws_json_1_0(
        value["target"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "target_name" in value:
        out["TargetName"] = value["target_name"]
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    if "role_tags" in value:
        import capo_coda.types.role_tag_map

        out["RoleTags"] = capo_coda.types.role_tag_map.serialize_aws_json_1_0(
            value["role_tags"]
        )
    if "acceptance_acknowledgments" in value:
        import capo_coda.types.delegation_acknowledgment_list

        out["AcceptanceAcknowledgments"] = (
            capo_coda.types.delegation_acknowledgment_list.serialize_aws_json_1_0(
                value["acceptance_acknowledgments"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> DelegationDetail:
    out: DelegationDetail = {}  # type: ignore[typeddict-item]
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    if data.get("PackageArn") is not None:
        out["package_arn"] = data["PackageArn"]
    else:
        out["package_arn"] = ""
    if data.get("TargetAccountId") is not None:
        out["target_account_id"] = data["TargetAccountId"]
    else:
        out["target_account_id"] = ""
    if data.get("Status") is not None:
        import capo_coda.types.delegation_status

        out["status"] = capo_coda.types.delegation_status.deserialize_aws_json_1_0(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_coda.types.delegation_status.DelegationStatus", ""
        )
    if data.get("ExpiresAt") is not None:
        import capo_coda.types.timestamp

        out["expires_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["ExpiresAt"]
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("AcceptedAt") is not None:
        import capo_coda.types.timestamp

        out["accepted_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["AcceptedAt"]
        )
    if data.get("RevokedAt") is not None:
        import capo_coda.types.timestamp

        out["revoked_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["RevokedAt"]
        )
    if data.get("CreatedAt") is not None:
        import capo_coda.types.timestamp

        out["created_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_coda.types.timestamp

        out["updated_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("RenewalStatus") is not None:
        import capo_coda.types.renewal_status

        out["renewal_status"] = capo_coda.types.renewal_status.deserialize_aws_json_1_0(
            data["RenewalStatus"]
        )
    if data.get("ProposedExpiresAt") is not None:
        import capo_coda.types.timestamp

        out["proposed_expires_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["ProposedExpiresAt"]
        )
    if data.get("DefaultAccessGroupArn") is not None:
        out["default_access_group_arn"] = data["DefaultAccessGroupArn"]
    if data.get("Target") is not None:
        import capo_coda.types.delegation_target

        out["target"] = capo_coda.types.delegation_target.deserialize_aws_json_1_0(
            data["Target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("TargetName") is not None:
        out["target_name"] = data["TargetName"]
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    if data.get("RoleTags") is not None:
        import capo_coda.types.role_tag_map

        out["role_tags"] = capo_coda.types.role_tag_map.deserialize_aws_json_1_0(
            data["RoleTags"]
        )
    if data.get("AcceptanceAcknowledgments") is not None:
        import capo_coda.types.delegation_acknowledgment_list

        out["acceptance_acknowledgments"] = (
            capo_coda.types.delegation_acknowledgment_list.deserialize_aws_json_1_0(
                data["AcceptanceAcknowledgments"]
            )
        )
    return out


def redact_sensitive(value: DelegationDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "target_name" in value:
        out["target_name"] = "*** Sensitive Data Redacted ***"
    return out
