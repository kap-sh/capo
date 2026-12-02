"""Generated from Smithy shape ``com.amazonaws.iam#ListWorkloadIdentityProvidersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.marker_type
    import capo_iam.types.max_items_type
    import capo_iam.types.workload_identity_provider_scope_type


class ListWorkloadIdentityProvidersRequest(TypedDict, closed=True):
    resource_scope: NotRequired[
        "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType"
    ]
    """<p>The collection to list. <code>ACCOUNT</code> lists the providers in your account and <code>ORGANIZATION</code> lists the providers in your organization. If you do not include this parameter, it defaults to <code>ACCOUNT</code>.</p>"""
    marker: NotRequired["capo_iam.types.marker_type.markerType"]
    """<p>Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the <code>Marker</code> element in the response that you received to indicate where the next call should start.</p>"""
    max_items: NotRequired["capo_iam.types.max_items_type.maxItemsType"]
    """<p>Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the <code>IsTruncated</code> response element is <code>true</code>. Note that IAM might return fewer results, even when there are more results available. In that case, the <code>IsTruncated</code> response element returns <code>true</code>, and <code>Marker</code> contains a value to include in the subsequent call that tells the service where to continue from.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ListWorkloadIdentityProvidersRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_scope" in value:
        import capo_iam.types.workload_identity_provider_scope_type

        capo_iam.types.workload_identity_provider_scope_type.serialize_query(
            value["resource_scope"], pairs, f"{key_prefix}ResourceScope"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))


def deserialize_query(el: Element) -> ListWorkloadIdentityProvidersRequest:
    out: ListWorkloadIdentityProvidersRequest = {}  # type: ignore[typeddict-item]
    child_resource_scope = el.find("ResourceScope")
    if child_resource_scope is not None:
        import capo_iam.types.workload_identity_provider_scope_type

        out["resource_scope"] = (
            capo_iam.types.workload_identity_provider_scope_type.deserialize_query(
                child_resource_scope
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    return out
