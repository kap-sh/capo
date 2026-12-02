"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiInventoryItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.account_id
    import capo_apiportal.types.classification
    import capo_apiportal.types.discovery_source
    import capo_apiportal.types.host
    import capo_apiportal.types.http_method
    import capo_apiportal.types.managed_by
    import capo_apiportal.types.path
    import capo_apiportal.types.resource_arn
    import capo_apiportal.types.visibility
    import capo_apiportal.types.waf_status
    import capo_apiportal.types.workload_list


class ApiInventoryItem(TypedDict, closed=True):
    method: "capo_apiportal.types.http_method.HttpMethod"
    """The HTTP method of the API."""
    host: "capo_apiportal.types.host.Host"
    port: "int"
    """The port the API listens on, from 0 to 65535."""
    path: "capo_apiportal.types.path.Path"
    """The request path of the API."""
    account_id: "capo_apiportal.types.account_id.AccountId"
    """The AWS account ID that owns the API."""
    resource_arn: "capo_apiportal.types.resource_arn.ResourceArn"
    """The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer."""
    region: "str"
    """The AWS Region the API was discovered in."""
    discovery_source: "capo_apiportal.types.discovery_source.DiscoverySource"
    first_seen: NotRequired["datetime.datetime"]
    """When discovery first observed the API."""
    last_seen: NotRequired["datetime.datetime"]
    """When discovery most recently observed the API."""
    visibility: NotRequired["capo_apiportal.types.visibility.Visibility"]
    waf_status: NotRequired["capo_apiportal.types.waf_status.WafStatus"]
    classification: NotRequired["capo_apiportal.types.classification.Classification"]
    managed_by: NotRequired["capo_apiportal.types.managed_by.ManagedBy"]
    workloads: NotRequired["capo_apiportal.types.workload_list.WorkloadList"]
    """AI protocols seen in this API's traffic, each listed at most once. Absent when none has been reported, which includes an account that has not enabled AI discovery."""


# --- restJson1 ser/de ---
def serialize_json(value: ApiInventoryItem) -> dict:
    out: dict = {}
    import capo_apiportal.types.http_method

    out["method"] = capo_apiportal.types.http_method.serialize_json(value["method"])
    out["host"] = value["host"]
    out["port"] = value["port"]
    out["path"] = value["path"]
    out["accountId"] = value["account_id"]
    out["resourceArn"] = value["resource_arn"]
    out["region"] = value["region"]
    import capo_apiportal.types.discovery_source

    out["discoverySource"] = capo_apiportal.types.discovery_source.serialize_json(
        value["discovery_source"]
    )
    if "first_seen" in value:
        import capo_apiportal.types._prelude.timestamp

        out["firstSeen"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["first_seen"]
        )
    if "last_seen" in value:
        import capo_apiportal.types._prelude.timestamp

        out["lastSeen"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["last_seen"]
        )
    if "visibility" in value:
        import capo_apiportal.types.visibility

        out["visibility"] = capo_apiportal.types.visibility.serialize_json(
            value["visibility"]
        )
    if "waf_status" in value:
        import capo_apiportal.types.waf_status

        out["wafStatus"] = capo_apiportal.types.waf_status.serialize_json(
            value["waf_status"]
        )
    if "classification" in value:
        import capo_apiportal.types.classification

        out["classification"] = capo_apiportal.types.classification.serialize_json(
            value["classification"]
        )
    if "managed_by" in value:
        import capo_apiportal.types.managed_by

        out["managedBy"] = capo_apiportal.types.managed_by.serialize_json(
            value["managed_by"]
        )
    if "workloads" in value:
        import capo_apiportal.types.workload_list

        out["workloads"] = capo_apiportal.types.workload_list.serialize_json(
            value["workloads"]
        )
    return out


def deserialize_json(data: dict) -> ApiInventoryItem:
    out: ApiInventoryItem = {}  # type: ignore[typeddict-item]
    if data.get("method") is not None:
        import capo_apiportal.types.http_method

        out["method"] = capo_apiportal.types.http_method.deserialize_json(
            data["method"]
        )
    else:
        import typing

        out["method"] = typing.cast("capo_apiportal.types.http_method.HttpMethod", "")
    if data.get("host") is not None:
        out["host"] = data["host"]
    else:
        out["host"] = ""
    if data.get("port") is not None:
        out["port"] = data["port"]
    else:
        out["port"] = 0
    if data.get("path") is not None:
        out["path"] = data["path"]
    else:
        out["path"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("discoverySource") is not None:
        import capo_apiportal.types.discovery_source

        out["discovery_source"] = (
            capo_apiportal.types.discovery_source.deserialize_json(
                data["discoverySource"]
            )
        )
    else:
        import typing

        out["discovery_source"] = typing.cast(
            "capo_apiportal.types.discovery_source.DiscoverySource", ""
        )
    if data.get("firstSeen") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["first_seen"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["firstSeen"]
        )
    if data.get("lastSeen") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["last_seen"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["lastSeen"]
        )
    if data.get("visibility") is not None:
        import capo_apiportal.types.visibility

        out["visibility"] = capo_apiportal.types.visibility.deserialize_json(
            data["visibility"]
        )
    if data.get("wafStatus") is not None:
        import capo_apiportal.types.waf_status

        out["waf_status"] = capo_apiportal.types.waf_status.deserialize_json(
            data["wafStatus"]
        )
    if data.get("classification") is not None:
        import capo_apiportal.types.classification

        out["classification"] = capo_apiportal.types.classification.deserialize_json(
            data["classification"]
        )
    if data.get("managedBy") is not None:
        import capo_apiportal.types.managed_by

        out["managed_by"] = capo_apiportal.types.managed_by.deserialize_json(
            data["managedBy"]
        )
    if data.get("workloads") is not None:
        import capo_apiportal.types.workload_list

        out["workloads"] = capo_apiportal.types.workload_list.deserialize_json(
            data["workloads"]
        )
    return out
