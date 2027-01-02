"""Generated from Smithy shape ``com.amazonaws.outposts#ListAssetInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_instance_list
    import capo_outposts.types.token


class ListAssetInstancesOutput(TypedDict, closed=True):
    asset_instances: NotRequired[
        "capo_outposts.types.asset_instance_list.AssetInstanceList"
    ]
    """<p>List of instances owned by all accounts on the Outpost. Does not include Amazon EBS or Amazon S3 instances.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetInstancesOutput:
    out: ListAssetInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("AssetInstances") is not None:
        import capo_outposts.types.asset_instance_list

        out["asset_instances"] = (
            capo_outposts.types.asset_instance_list._deserialize_json(
                data["AssetInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
