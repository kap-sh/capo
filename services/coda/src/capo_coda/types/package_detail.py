"""Generated from Smithy shape ``com.amazonaws.coda#PackageDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn_list
    import capo_coda.types.description
    import capo_coda.types.owner_type
    import capo_coda.types.package_arn
    import capo_coda.types.package_name
    import capo_coda.types.tag_map
    import capo_coda.types.timestamp


class PackageDetail(TypedDict, closed=True):
    package_arn: "capo_coda.types.package_arn.PackageArn"
    """<p>The ARN of the package.</p>"""
    owner_type: "capo_coda.types.owner_type.OwnerType"
    """<p>The type of owner of the package.</p>"""
    name: "capo_coda.types.package_name.PackageName"
    """<p>The name of the package.</p>"""
    description: NotRequired["capo_coda.types.description.Description"]
    """<p>A description of the package.</p>"""
    capability_arns: "capo_coda.types.capability_arn_list.CapabilityArnList"
    """<p>The ARNs of the capabilities bundled in the package.</p>"""
    created_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the package was created.</p>"""
    updated_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The date and time when the package was last updated.</p>"""
    tags: NotRequired["capo_coda.types.tag_map.TagMap"]
    """<p>The tags attached to the package.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PackageDetail) -> dict:
    out: dict = {}
    out["PackageArn"] = value["package_arn"]
    import capo_coda.types.owner_type

    out["OwnerType"] = capo_coda.types.owner_type.serialize_aws_json_1_0(
        value["owner_type"]
    )
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_coda.types.capability_arn_list

    out["CapabilityArns"] = capo_coda.types.capability_arn_list.serialize_aws_json_1_0(
        value["capability_arns"]
    )
    import capo_coda.types.timestamp

    out["CreatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["created_at"]
    )
    import capo_coda.types.timestamp

    out["UpdatedAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["updated_at"]
    )
    if "tags" in value:
        import capo_coda.types.tag_map

        out["Tags"] = capo_coda.types.tag_map.serialize_aws_json_1_0(value["tags"])
    return out


def deserialize_aws_json_1_0(data: dict) -> PackageDetail:
    out: PackageDetail = {}  # type: ignore[typeddict-item]
    if data.get("PackageArn") is not None:
        out["package_arn"] = data["PackageArn"]
    else:
        out["package_arn"] = ""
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
    if data.get("CapabilityArns") is not None:
        import capo_coda.types.capability_arn_list

        out["capability_arns"] = (
            capo_coda.types.capability_arn_list.deserialize_aws_json_1_0(
                data["CapabilityArns"]
            )
        )
    else:
        out["capability_arns"] = []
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
    if data.get("Tags") is not None:
        import capo_coda.types.tag_map

        out["tags"] = capo_coda.types.tag_map.deserialize_aws_json_1_0(data["Tags"])
    return out
