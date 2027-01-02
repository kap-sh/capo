"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.tag_list_type
    import capo_iam.types.workload_identity_domain_type
    import capo_iam.types.workload_identity_provider_description_type
    import capo_iam.types.workload_identity_provider_name_type
    import capo_iam.types.workload_identity_provider_scheme_type
    import capo_iam.types.workload_identity_provider_scope_type


class CreateWorkloadIdentityProviderRequest(TypedDict, closed=True):
    provider_name: "capo_iam.types.workload_identity_provider_name_type.workloadIdentityProviderNameType"
    """<p>The friendly name of the provider to create. The name must be unique within the collection the provider is created in, and it becomes the resource name segment of the provider's ARN.</p>"""
    description: NotRequired[
        "capo_iam.types.workload_identity_provider_description_type.workloadIdentityProviderDescriptionType"
    ]
    """<p>A description of the provider. If you omit it, the provider carries no description and responses omit the <code>Description</code> element.</p>"""
    scheme: "capo_iam.types.workload_identity_provider_scheme_type.workloadIdentityProviderSchemeType"
    """<p>The naming scheme of the identifiers minted under the provider.</p> <ul> <li> <p> <code>SPIFFE</code> – Renders the identifier in the form defined by SPIFFE (Secure Production Identity Framework For Everyone), an open standard for workload identity, rooted at the provider's <code>WorkloadIdentityDomain</code>.</p> </li> <li> <p> <code>NONE</code> – Renders the path alone, with neither the <code>spiffe://</code> prefix nor the domain.</p> </li> </ul>"""
    workload_identity_domain: NotRequired[
        "capo_iam.types.workload_identity_domain_type.WorkloadIdentityDomainType"
    ]
    """<p>The domain that roots the identifiers minted under the provider. Use lowercase characters only.</p> <p>This parameter is required when <code>Scheme</code> is <code>SPIFFE</code>, because the domain is the naming root rendered into every identifier. Do not include it when <code>Scheme</code> is <code>NONE</code>.</p>"""
    resource_scope: NotRequired[
        "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType"
    ]
    """<p>The scope the provider is created at, which is fixed at creation. <code>ACCOUNT</code> creates the provider in your account and <code>ORGANIZATION</code> creates it in your organization. If you do not include this parameter, it defaults to <code>ACCOUNT</code>.</p>"""
    tags: NotRequired["capo_iam.types.tag_list_type.tagListType"]
    """<p>A list of tags that you want to attach to the new provider. Each tag consists of a key name and an associated value. Both members of a tag are required. Tag keys are case sensitive, and two tag keys that differ only in case are rejected with <code>InvalidInputException</code>. For more information about tagging, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html">Tagging IAM resources</a> in the <i>IAM User Guide</i>.</p> <note> <p>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created.</p> </note>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateWorkloadIdentityProviderRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ProviderName", str(value["provider_name"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    import capo_iam.types.workload_identity_provider_scheme_type

    capo_iam.types.workload_identity_provider_scheme_type._serialize_query(
        value["scheme"], pairs, f"{key_prefix}Scheme"
    )
    if "workload_identity_domain" in value:
        pairs.append(
            (
                f"{key_prefix}WorkloadIdentityDomain",
                str(value["workload_identity_domain"]),
            )
        )
    if "resource_scope" in value:
        import capo_iam.types.workload_identity_provider_scope_type

        capo_iam.types.workload_identity_provider_scope_type._serialize_query(
            value["resource_scope"], pairs, f"{key_prefix}ResourceScope"
        )
    if "tags" in value:
        import capo_iam.types.tag_list_type

        capo_iam.types.tag_list_type._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
