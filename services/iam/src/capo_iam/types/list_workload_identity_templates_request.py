"""Generated from Smithy shape ``com.amazonaws.iam#ListWorkloadIdentityTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.marker_type
    import capo_iam.types.max_items_type
    import capo_iam.types.workload_identity_resource_scope_type
    import capo_iam.types.workload_identity_template_filter_type


class ListWorkloadIdentityTemplatesRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider whose templates are listed.</p>"""
    resource_scope: NotRequired[
        "capo_iam.types.workload_identity_resource_scope_type.WorkloadIdentityResourceScopeType"
    ]
    """<p>The scope to list templates at.</p>"""
    marker: NotRequired["capo_iam.types.marker_type.markerType"]
    """<p>Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the <code>Marker</code> element in the response that you received to indicate where the next call should start.</p>"""
    max_items: NotRequired["capo_iam.types.max_items_type.maxItemsType"]
    """<p>Use this only when paginating results to indicate the maximum number of items you want in the response. If additional items exist beyond the maximum you specify, the <code>IsTruncated</code> response element is <code>true</code>. Note that IAM might return fewer results, even when there are more results available. In that case, the <code>IsTruncated</code> response element returns <code>true</code>, and <code>Marker</code> contains a value to include in the subsequent call that tells the service where to continue from.</p>"""
    filter: NotRequired[
        "capo_iam.types.workload_identity_template_filter_type.workloadIdentityTemplateFilterType"
    ]
    """<p>A filter expression that narrows the page to templates whose attestation policy admits a given service principal.</p> <p>The only supported attribute is <code>service_principal</code> and the only supported filter type is <code>=</code>, so an expression reads <code>service_principal = "eks.amazonaws.com"</code>. The value is the service principal as it is written in a policy, for example <code>eks.amazonaws.com</code>. Whitespace around <code>=</code> is optional. If you omit the filter, the list is not filtered. A filter that is present but blank is rejected. A value that IAM does not recognize as a service principal returns <code>InvalidInputException</code> rather than an empty page.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListWorkloadIdentityTemplatesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityProviderArn",
            str(value["workload_identity_provider_arn"]),
        )
    )
    if "resource_scope" in value:
        import capo_iam.types.workload_identity_resource_scope_type

        capo_iam.types.workload_identity_resource_scope_type._serialize_query(
            value["resource_scope"], pairs, f"{key_prefix}ResourceScope"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))
    if "filter" in value:
        pairs.append((f"{key_prefix}Filter", str(value["filter"])))
