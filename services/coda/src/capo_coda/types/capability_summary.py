"""Generated from Smithy shape ``com.amazonaws.coda#CapabilitySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.capability_name
    import capo_coda.types.capability_type
    import capo_coda.types.description
    import capo_coda.types.owner_type
    import capo_coda.types.role_name
    import capo_coda.types.timestamp


class CapabilitySummary(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability.</p>"""
    owner_type: "capo_coda.types.owner_type.OwnerType"
    """<p>The type of owner of the capability.</p>"""
    name: "capo_coda.types.capability_name.CapabilityName"
    """<p>The name of the capability.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the capability.</p>"""
    type: "capo_coda.types.capability_type.CapabilityType"
    """<p>The type of the capability.</p>"""
    default_role_name: NotRequired["capo_coda.types.role_name.RoleName"]
    """<p>The default name for the IAM role provisioned in linked accounts.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the capability was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the capability was last updated.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CapabilitySummary) -> dict:
    out: dict = {}
    out["CapabilityArn"] = value["capability_arn"]
    import capo_coda.types.owner_type

    out["OwnerType"] = capo_coda.types.owner_type.serialize_aws_json_1_0(
        value["owner_type"]
    )
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_coda.types.capability_type

    out["Type"] = capo_coda.types.capability_type.serialize_aws_json_1_0(value["type"])
    if "default_role_name" in value:
        out["DefaultRoleName"] = value["default_role_name"]
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CapabilitySummary:
    out: CapabilitySummary = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    if data.get("OwnerType") is not None:
        import capo_coda.types.owner_type

        out["owner_type"] = capo_coda.types.owner_type.deserialize_aws_json_1_0(
            data["OwnerType"]
        )
    else:
        import typing

        out["owner_type"] = typing.cast("capo_coda.types.owner_type.OwnerType", "")
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        import capo_coda.types.capability_type

        out["type"] = capo_coda.types.capability_type.deserialize_aws_json_1_0(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast("capo_coda.types.capability_type.CapabilityType", "")
    if data.get("DefaultRoleName") is not None:
        out["default_role_name"] = data["DefaultRoleName"]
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
    return out
