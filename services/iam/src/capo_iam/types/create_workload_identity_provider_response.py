"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.date_type
    import capo_iam.types.id_type
    import capo_iam.types.tag_list_type
    import capo_iam.types.workload_identity_domain_type
    import capo_iam.types.workload_identity_outbound_signers
    import capo_iam.types.workload_identity_provider_description_type
    import capo_iam.types.workload_identity_provider_name_type
    import capo_iam.types.workload_identity_provider_scheme_type
    import capo_iam.types.workload_identity_provider_scope_type


class CreateWorkloadIdentityProviderResponse(TypedDict, closed=True):
    arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) specifying the provider, for example <code>arn:aws:iam::111122223333:workload-identity-provider/PaymentsProd</code>. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    resource_scope: "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType"
    """<p>The resolved scope of the provider, so <code>ACCOUNT</code> is reported when the request omitted it.</p>"""
    provider_name: "capo_iam.types.workload_identity_provider_name_type.workloadIdentityProviderNameType"
    """<p>The friendly name of the provider, as supplied on the request.</p>"""
    provider_id: "capo_iam.types.id_type.idType"
    """<p>The unique identifier of the provider, which does not change for the life of the provider. IAM prefixes it with <code>AWPA</code> for an account-scoped provider and <code>AWPO</code> for an organization-scoped provider.</p>"""
    description: NotRequired[
        "capo_iam.types.workload_identity_provider_description_type.workloadIdentityProviderDescriptionType"
    ]
    """<p>The description of the provider. Present only when the provider carries one.</p>"""
    scheme: "capo_iam.types.workload_identity_provider_scheme_type.workloadIdentityProviderSchemeType"
    """<p>The naming scheme of the provider. <code>SPIFFE</code> roots every identifier at the provider's domain, and <code>NONE</code> renders the path alone.</p>"""
    workload_identity_domain: NotRequired[
        "capo_iam.types.workload_identity_domain_type.WorkloadIdentityDomainType"
    ]
    """<p>The domain that roots the identifiers minted under the provider. Present only when a domain is claimed.</p>"""
    outbound_signers: NotRequired[
        "capo_iam.types.workload_identity_outbound_signers.WorkloadIdentityOutboundSigners"
    ]
    """<p>The provider's outbound signing material. On a create this carries the JWT signers only, one for each supported signing algorithm, plus the publishing endpoints. The <code>X509</code> list is empty, because you attach a certificate authority after the provider exists. Present only when the provider holds signing material.</p>"""
    tags: NotRequired["capo_iam.types.tag_list_type.tagListType"]
    """<p>The tags attached to the provider. Present only when the provider carries tags. For more information about tagging, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html">Tagging IAM resources</a> in the <i>IAM User Guide</i>.</p>"""
    create_date: "capo_iam.types.date_type.dateType"
    """<p>The date and time, in ISO 8601 date-time format, when the provider was created.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateWorkloadIdentityProviderResponse:
    out: CreateWorkloadIdentityProviderResponse = {}  # type: ignore[typeddict-item]
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    else:
        out["arn"] = ""
    child_resource_scope = el.find("ResourceScope")
    if child_resource_scope is not None:
        import capo_iam.types.workload_identity_provider_scope_type

        out["resource_scope"] = (
            capo_iam.types.workload_identity_provider_scope_type._deserialize_query(
                child_resource_scope
            )
        )
    else:
        import typing

        out["resource_scope"] = typing.cast(
            "capo_iam.types.workload_identity_provider_scope_type.workloadIdentityProviderScopeType",
            "",
        )
    child_provider_name = el.find("ProviderName")
    if child_provider_name is not None:
        out["provider_name"] = str(child_provider_name.text or "")
    else:
        out["provider_name"] = ""
    child_provider_id = el.find("ProviderId")
    if child_provider_id is not None:
        out["provider_id"] = str(child_provider_id.text or "")
    else:
        out["provider_id"] = ""
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_scheme = el.find("Scheme")
    if child_scheme is not None:
        import capo_iam.types.workload_identity_provider_scheme_type

        out["scheme"] = (
            capo_iam.types.workload_identity_provider_scheme_type._deserialize_query(
                child_scheme
            )
        )
    else:
        import typing

        out["scheme"] = typing.cast(
            "capo_iam.types.workload_identity_provider_scheme_type.workloadIdentityProviderSchemeType",
            "",
        )
    child_workload_identity_domain = el.find("WorkloadIdentityDomain")
    if child_workload_identity_domain is not None:
        out["workload_identity_domain"] = str(child_workload_identity_domain.text or "")
    child_outbound_signers = el.find("OutboundSigners")
    if child_outbound_signers is not None:
        import capo_iam.types.workload_identity_outbound_signers

        out["outbound_signers"] = (
            capo_iam.types.workload_identity_outbound_signers._deserialize_query(
                child_outbound_signers
            )
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_iam.types.tag_list_type

        out["tags"] = capo_iam.types.tag_list_type._deserialize_query(child_tags)
    child_create_date = el.find("CreateDate")
    if child_create_date is not None:
        import capo_iam.types.date_type

        out["create_date"] = capo_iam.types.date_type._deserialize_query(
            child_create_date
        )
    else:
        import datetime

        out["create_date"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
