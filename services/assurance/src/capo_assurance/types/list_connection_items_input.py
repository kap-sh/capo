"""Generated from Smithy shape ``com.amazonaws.assurance#ListConnectionItemsInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_id
    import capo_assurance.types.connection_item_id
    import capo_assurance.types.connection_provider_key
    import capo_assurance.types.environment_arn
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token


class ListConnectionItemsInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of this governance environment.</p>"""
    connection_id: NotRequired["capo_assurance.types.connection_id.ConnectionId"]
    """<p>The ID of the GitHub or SharePoint connection to browse, as returned by <code>ListEnvironmentConnections</code>. An Amazon S3 connection has no ID. To browse one, use <code>providerConfig</code>.</p> <p>Specify either <code>connectionId</code> or <code>providerConfig</code>, but not both.</p>"""
    provider_config: NotRequired[
        "capo_assurance.types.connection_provider_key.ConnectionProviderKey"
    ]
    """<p>The connection to browse, identified by what it connects to.</p>"""
    parent_id: NotRequired["capo_assurance.types.connection_item_id.ConnectionItemId"]
    """<p>The ID of the item whose contents you want to list. To list the top level, omit this parameter.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of items to return on one page. If you omit it, the operation uses its default page size.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListConnectionItemsInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "connection_id" in value:
        out["connectionId"] = value["connection_id"]
    if "provider_config" in value:
        import capo_assurance.types.connection_provider_key

        out["providerConfig"] = (
            capo_assurance.types.connection_provider_key.serialize_cbor(
                value["provider_config"]
            )
        )
    if "parent_id" in value:
        out["parentId"] = value["parent_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListConnectionItemsInput:
    out: ListConnectionItemsInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    if data.get("providerConfig") is not None:
        import capo_assurance.types.connection_provider_key

        out["provider_config"] = (
            capo_assurance.types.connection_provider_key.deserialize_cbor(
                data["providerConfig"]
            )
        )
    if data.get("parentId") is not None:
        out["parent_id"] = data["parentId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListConnectionItemsInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parent_id" in value:
        out["parent_id"] = "*** Sensitive Data Redacted ***"
    return out
