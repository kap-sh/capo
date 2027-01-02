"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateVpcLinkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.security_group_id_list
    import capo_apigatewayv2.types.string_with_length_between0_and1024
    import capo_apigatewayv2.types.string_with_length_between1_and128
    import capo_apigatewayv2.types.subnet_id_list
    import capo_apigatewayv2.types.tags
    import capo_apigatewayv2.types.vpc_link_status
    import capo_apigatewayv2.types.vpc_link_version


class UpdateVpcLinkResponse(TypedDict, closed=True):
    created_date: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the VPC link was created.</p>"""
    name: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and128.StringWithLengthBetween1And128"
    ]
    """<p>The name of the VPC link.</p>"""
    security_group_ids: NotRequired[
        "capo_apigatewayv2.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>A list of security group IDs for the VPC link.</p>"""
    subnet_ids: NotRequired["capo_apigatewayv2.types.subnet_id_list.SubnetIdList"]
    """<p>A list of subnet IDs to include in the VPC link.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>Tags for the VPC link.</p>"""
    vpc_link_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The ID of the VPC link.</p>"""
    vpc_link_status: NotRequired[
        "capo_apigatewayv2.types.vpc_link_status.VpcLinkStatus"
    ]
    """<p>The status of the VPC link.</p>"""
    vpc_link_status_message: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between0_and1024.StringWithLengthBetween0And1024"
    ]
    """<p>A message summarizing the cause of the status of the VPC link.</p>"""
    vpc_link_version: NotRequired[
        "capo_apigatewayv2.types.vpc_link_version.VpcLinkVersion"
    ]
    """<p>The version of the VPC link.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVpcLinkResponse:
    out: UpdateVpcLinkResponse = {}  # type: ignore[typeddict-item]
    if data.get("createdDate") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["created_date"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("securityGroupIds") is not None:
        import capo_apigatewayv2.types.security_group_id_list

        out["security_group_ids"] = (
            capo_apigatewayv2.types.security_group_id_list._deserialize_json(
                data["securityGroupIds"]
            )
        )
    if data.get("subnetIds") is not None:
        import capo_apigatewayv2.types.subnet_id_list

        out["subnet_ids"] = capo_apigatewayv2.types.subnet_id_list._deserialize_json(
            data["subnetIds"]
        )
    if data.get("tags") is not None:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._deserialize_json(data["tags"])
    if data.get("vpcLinkId") is not None:
        out["vpc_link_id"] = data["vpcLinkId"]
    if data.get("vpcLinkStatus") is not None:
        import capo_apigatewayv2.types.vpc_link_status

        out["vpc_link_status"] = (
            capo_apigatewayv2.types.vpc_link_status._deserialize_json(
                data["vpcLinkStatus"]
            )
        )
    if data.get("vpcLinkStatusMessage") is not None:
        out["vpc_link_status_message"] = data["vpcLinkStatusMessage"]
    if data.get("vpcLinkVersion") is not None:
        import capo_apigatewayv2.types.vpc_link_version

        out["vpc_link_version"] = (
            capo_apigatewayv2.types.vpc_link_version._deserialize_json(
                data["vpcLinkVersion"]
            )
        )
    return out
