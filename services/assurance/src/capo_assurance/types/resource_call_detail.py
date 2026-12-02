"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceCallDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.cloud_formation_resource_type
    import capo_assurance.types.resource_access_type
    import capo_assurance.types.resource_arn


class ResourceCallDetail(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_assurance.types.cloud_formation_resource_type.CloudFormationResourceType"
    ]
    """<p>The AWS CloudFormation resource type of the resource, such as <code>AWS::DynamoDB::Table</code>. The response omits this field when the type isn't known.</p>"""
    arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The ARN of the resource.</p>"""
    access_type: "capo_assurance.types.resource_access_type.ResourceAccessType"
    """<p>The kind of access that the agent had to the resource. Valid values:</p> <ul> <li> <p> <code>READ</code> – The agent only read the resource.</p> </li> <li> <p> <code>WRITE</code> – The agent made at least one call that changed the resource.</p> </li> </ul>"""
    success_count: "int"
    """<p>The number of calls to the resource that succeeded.</p>"""
    failure_count: "int"
    """<p>The number of calls to the resource that failed.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceCallDetail) -> dict:
    out: dict = {}
    if "resource_type" in value:
        out["resourceType"] = value["resource_type"]
    out["arn"] = value["arn"]
    import capo_assurance.types.resource_access_type

    out["accessType"] = capo_assurance.types.resource_access_type.serialize_cbor(
        value["access_type"]
    )
    out["successCount"] = value["success_count"]
    out["failureCount"] = value["failure_count"]
    return out


def deserialize_cbor(data: dict) -> ResourceCallDetail:
    out: ResourceCallDetail = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("accessType") is not None:
        import capo_assurance.types.resource_access_type

        out["access_type"] = capo_assurance.types.resource_access_type.deserialize_cbor(
            data["accessType"]
        )
    else:
        import typing

        out["access_type"] = typing.cast(
            "capo_assurance.types.resource_access_type.ResourceAccessType", ""
        )
    if data.get("successCount") is not None:
        out["success_count"] = data["successCount"]
    else:
        out["success_count"] = 0
    if data.get("failureCount") is not None:
        out["failure_count"] = data["failureCount"]
    else:
        out["failure_count"] = 0
    return out
