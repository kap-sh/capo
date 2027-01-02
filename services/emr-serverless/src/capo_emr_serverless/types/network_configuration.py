"""Generated from Smithy shape ``com.amazonaws.emrserverless#NetworkConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.security_group_ids
    import capo_emr_serverless.types.subnet_ids


class NetworkConfiguration(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_emr_serverless.types.subnet_ids.SubnetIds"]
    """<p>The array of subnet Ids for customer VPC connectivity.</p>"""
    security_group_ids: NotRequired[
        "capo_emr_serverless.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>The array of security group Ids for customer VPC connectivity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkConfiguration) -> dict:
    out: dict = {}
    if "subnet_ids" in value:
        import capo_emr_serverless.types.subnet_ids

        out["subnetIds"] = capo_emr_serverless.types.subnet_ids._serialize_json(
            value["subnet_ids"]
        )
    if "security_group_ids" in value:
        import capo_emr_serverless.types.security_group_ids

        out["securityGroupIds"] = (
            capo_emr_serverless.types.security_group_ids._serialize_json(
                value["security_group_ids"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NetworkConfiguration:
    out: NetworkConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("subnetIds") is not None:
        import capo_emr_serverless.types.subnet_ids

        out["subnet_ids"] = capo_emr_serverless.types.subnet_ids._deserialize_json(
            data["subnetIds"]
        )
    if data.get("securityGroupIds") is not None:
        import capo_emr_serverless.types.security_group_ids

        out["security_group_ids"] = (
            capo_emr_serverless.types.security_group_ids._deserialize_json(
                data["securityGroupIds"]
            )
        )
    return out
