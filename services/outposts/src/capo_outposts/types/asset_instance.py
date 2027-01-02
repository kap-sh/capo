"""Generated from Smithy shape ``com.amazonaws.outposts#AssetInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.account_id
    import capo_outposts.types.asset_id
    import capo_outposts.types.aws_service_name
    import capo_outposts.types.instance_id
    import capo_outposts.types.outpost_instance_type


class AssetInstance(TypedDict, closed=True):
    instance_id: NotRequired["capo_outposts.types.instance_id.InstanceId"]
    """<p>The ID of the instance.</p>"""
    instance_type: NotRequired[
        "capo_outposts.types.outpost_instance_type.OutpostInstanceType"
    ]
    """<p>The type of instance.</p>"""
    asset_id: NotRequired["capo_outposts.types.asset_id.AssetId"]
    """<p>The ID of the asset. An Outpost asset can be a single server within an Outposts rack or an Outposts server configuration.</p>"""
    account_id: NotRequired["capo_outposts.types.account_id.AccountId"]
    aws_service_name: NotRequired["capo_outposts.types.aws_service_name.AWSServiceName"]
    """<p>The Amazon Web Services service name of the instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetInstance:
    out: AssetInstance = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("AssetId") is not None:
        out["asset_id"] = data["AssetId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("AwsServiceName") is not None:
        import capo_outposts.types.aws_service_name

        out["aws_service_name"] = (
            capo_outposts.types.aws_service_name._deserialize_json(
                data["AwsServiceName"]
            )
        )
    return out
