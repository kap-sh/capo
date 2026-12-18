"""Generated from Smithy shape ``com.amazonaws.connect#ListInstanceStorageConfigsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.instance_storage_resource_type
    import capo_connect.types.max_result10
    import capo_connect.types.next_token


class ListInstanceStorageConfigsRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    resource_type: (
        "capo_connect.types.instance_storage_resource_type.InstanceStorageResourceType"
    )
    """<p>A valid resource type.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_connect.types.max_result10.MaxResult10"]
    """<p>The maximum number of results to return per page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInstanceStorageConfigsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListInstanceStorageConfigsRequest:
    out: ListInstanceStorageConfigsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("ResourceType") is not None:
        import capo_connect.types.instance_storage_resource_type

        out["resource_type"] = (
            capo_connect.types.instance_storage_resource_type.deserialize_json(
                data["ResourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_connect.types.instance_storage_resource_type.InstanceStorageResourceType",
            "",
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
