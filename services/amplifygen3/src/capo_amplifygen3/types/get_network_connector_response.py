"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetNetworkConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.network_connector_arn
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.network_connector_role_arn
    import capo_amplifygen3.types.network_connector_status
    import capo_amplifygen3.types.security_group_id_list
    import capo_amplifygen3.types.subnet_id_list


class GetNetworkConnectorResponse(TypedDict, closed=True):
    network_connector_name: (
        "capo_amplifygen3.types.network_connector_name.NetworkConnectorName"
    )
    """<p>The name of the network connector.</p>"""
    network_connector_arn: (
        "capo_amplifygen3.types.network_connector_arn.NetworkConnectorArn"
    )
    """<p>The Amazon Resource Name (ARN) of the network connector.</p>"""
    subnet_ids: "capo_amplifygen3.types.subnet_id_list.SubnetIdList"
    """<p>The IDs of the subnets.</p>"""
    security_group_ids: (
        "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList"
    )
    """<p>The IDs of the security groups.</p>"""
    network_connector_role_arn: (
        "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>"""
    status: "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
    """<p>The status of the network connector.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the network connector was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the network connector was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetNetworkConnectorResponse) -> dict:
    out: dict = {}
    out["NetworkConnectorName"] = value["network_connector_name"]
    out["NetworkConnectorArn"] = value["network_connector_arn"]
    import capo_amplifygen3.types.subnet_id_list

    out["SubnetIds"] = capo_amplifygen3.types.subnet_id_list.serialize_json(
        value["subnet_ids"]
    )
    import capo_amplifygen3.types.security_group_id_list

    out["SecurityGroupIds"] = (
        capo_amplifygen3.types.security_group_id_list.serialize_json(
            value["security_group_ids"]
        )
    )
    out["NetworkConnectorRoleArn"] = value["network_connector_role_arn"]
    import capo_amplifygen3.types.network_connector_status

    out["Status"] = capo_amplifygen3.types.network_connector_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetNetworkConnectorResponse:
    out: GetNetworkConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectorName") is not None:
        out["network_connector_name"] = data["NetworkConnectorName"]
    else:
        out["network_connector_name"] = ""
    if data.get("NetworkConnectorArn") is not None:
        out["network_connector_arn"] = data["NetworkConnectorArn"]
    else:
        out["network_connector_arn"] = ""
    if data.get("SubnetIds") is not None:
        import capo_amplifygen3.types.subnet_id_list

        out["subnet_ids"] = capo_amplifygen3.types.subnet_id_list.deserialize_json(
            data["SubnetIds"]
        )
    else:
        out["subnet_ids"] = []
    if data.get("SecurityGroupIds") is not None:
        import capo_amplifygen3.types.security_group_id_list

        out["security_group_ids"] = (
            capo_amplifygen3.types.security_group_id_list.deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    else:
        out["security_group_ids"] = []
    if data.get("NetworkConnectorRoleArn") is not None:
        out["network_connector_role_arn"] = data["NetworkConnectorRoleArn"]
    else:
        out["network_connector_role_arn"] = ""
    if data.get("Status") is not None:
        import capo_amplifygen3.types.network_connector_status

        out["status"] = (
            capo_amplifygen3.types.network_connector_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus", ""
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
