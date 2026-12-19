"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityGrantDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.capability_grant_arn
    import capo_coda.types.delegation_arn
    import capo_coda.types.grant_status
    import capo_coda.types.grant_type
    import capo_coda.types.linked_account_arn
    import capo_coda.types.parameter_value_list
    import capo_coda.types.role_arn
    import capo_coda.types.tag_map
    import capo_coda.types.timestamp


class CapabilityGrantDetail(TypedDict, closed=True):
    capability_grant_arn: "capo_coda.types.capability_grant_arn.CapabilityGrantArn"
    """<p>The ARN of the grant.</p>"""
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation that the grant belongs to.</p>"""
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability that the grant was issued against.</p>"""
    linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn"
    """<p>The ARN of the linked account that the grant is for. For a <code>DELEGATION_AND_ACCESS</code> grant, the grant's IAM role is in this account.</p>"""
    type: "capo_coda.types.grant_type.GrantType"
    """<p>The type of the grant.</p>"""
    status: "capo_coda.types.grant_status.GrantStatus"
    """<p>The status of the grant.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the grant was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the grant was last updated.</p>"""
    role_arn: NotRequired["capo_coda.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role provisioned for the grant. This member is present only for <code>DELEGATION_AND_ACCESS</code> grants.</p>"""
    parameters: NotRequired["capo_coda.types.parameter_value_list.ParameterValueList"]
    """<p>The parameter values of the grant, as supplied on its delegation.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags attached to the grant.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilityGrantDetail) -> dict:
    out: dict = {}
    out["CapabilityGrantArn"] = value["capability_grant_arn"]
    out["DelegationArn"] = value["delegation_arn"]
    out["CapabilityArn"] = value["capability_arn"]
    out["LinkedAccountArn"] = value["linked_account_arn"]
    import capo_coda.types.grant_type

    out["Type"] = capo_coda.types.grant_type.serialize_aws_json_1_0(value["type"])
    import capo_coda.types.grant_status

    out["Status"] = capo_coda.types.grant_status.serialize_aws_json_1_0(value["status"])
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "parameters" in value:
        import capo_coda.types.parameter_value_list

        out["Parameters"] = capo_coda.types.parameter_value_list.serialize_aws_json_1_0(
            value["parameters"]
        )
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> CapabilityGrantDetail:
    out: CapabilityGrantDetail = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityGrantArn") is not None:
        out["capability_grant_arn"] = data["CapabilityGrantArn"]
    else:
        out["capability_grant_arn"] = ""
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    if data.get("LinkedAccountArn") is not None:
        out["linked_account_arn"] = data["LinkedAccountArn"]
    else:
        out["linked_account_arn"] = ""
    if data.get("Type") is not None:
        import capo_coda.types.grant_type

        out["type"] = capo_coda.types.grant_type.deserialize_aws_json_1_0(data["Type"])
    else:
        import typing

        out["type"] = typing.cast("capo_coda.types.grant_type.GrantType", "")
    if data.get("Status") is not None:
        import capo_coda.types.grant_status

        out["status"] = capo_coda.types.grant_status.deserialize_aws_json_1_0(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_coda.types.grant_status.GrantStatus", "")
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
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Parameters") is not None:
        import capo_coda.types.parameter_value_list

        out["parameters"] = (
            capo_coda.types.parameter_value_list.deserialize_aws_json_1_0(
                data["Parameters"]
            )
        )
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out


def redact_sensitive(value: CapabilityGrantDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parameters" in value:
        import capo_coda.types.parameter_value_list

        out["parameters"] = capo_coda.types.parameter_value_list.redact_sensitive(
            value["parameters"]
        )
    return out
