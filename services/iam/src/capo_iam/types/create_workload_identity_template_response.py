"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.date_type
    import capo_iam.types.id_type
    import capo_iam.types.policy_document_type
    import capo_iam.types.tag_list_type
    import capo_iam.types.workload_identity_description_type
    import capo_iam.types.workload_identity_path_prefix_type
    import capo_iam.types.workload_identity_resource_scope_type
    import capo_iam.types.workload_identity_template_name_type
    import capo_iam.types.workload_identity_template_path_pattern_type


class CreateWorkloadIdentityTemplateResponse(TypedDict, closed=True):
    name: "capo_iam.types.workload_identity_template_name_type.WorkloadIdentityTemplateNameType"
    """<p>The name of the template. In template definition mode, the service renders it from the definition.</p>"""
    template_id: "capo_iam.types.id_type.idType"
    """<p>The template's immutable identifier, which is distinct from its ARN. IAM prefixes it with <code>AWTA</code> for an account-scoped template and <code>AWTO</code> for an organization-scoped template. A template that is deleted and recreated under the same name keeps the ARN but gets a new identifier.</p>"""
    description: NotRequired[
        "capo_iam.types.workload_identity_description_type.WorkloadIdentityDescriptionType"
    ]
    """<p>The description of the template. Omitted when none was supplied.</p>"""
    resource_scope: "capo_iam.types.workload_identity_resource_scope_type.WorkloadIdentityResourceScopeType"
    """<p>The resolved scope, so you learn which scope applied even when you omitted the parameter.</p>"""
    arn: "capo_iam.types.arn_type.arnType"
    """<p>The template's own Amazon Resource Name (ARN). <code>Name</code> is its leaf. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p> <p>For an <code>ORGANIZATION</code>-scoped template, the account segment of the ARN is the organization ID, for example <code>arn:aws:iam::o-abc123def4:workload-identity-template/PaymentsFleet</code>.</p>"""
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the provider the template was created under. In template definition mode, the service renders it from the definition.</p>"""
    path_prefix: NotRequired[
        "capo_iam.types.workload_identity_path_prefix_type.WorkloadIdentityPathPrefixType"
    ]
    """<p>The namespace the pattern sits under. Omitted when none was supplied.</p>"""
    path_pattern: "capo_iam.types.workload_identity_template_path_pattern_type.WorkloadIdentityTemplatePathPatternType"
    """<p>The pattern that workload identifiers are rendered from.</p>"""
    attestation_policy: NotRequired[
        "capo_iam.types.policy_document_type.policyDocumentType"
    ]
    """<p>The attestation policy set by this call. Echoed when a policy was set by this call, and omitted otherwise.</p>"""
    tags: NotRequired["capo_iam.types.tag_list_type.tagListType"]
    """<p>The tags attached to the template. Omitted when no tags were supplied. For more information about tagging, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html">Tagging IAM resources</a> in the <i>IAM User Guide</i>.</p>"""
    create_date: "capo_iam.types.date_type.dateType"
    """<p>The date and time, in ISO 8601 date-time format, when the template was created.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateWorkloadIdentityTemplateResponse:
    out: CreateWorkloadIdentityTemplateResponse = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    else:
        out["name"] = ""
    child_template_id = el.find("TemplateId")
    if child_template_id is not None:
        out["template_id"] = str(child_template_id.text or "")
    else:
        out["template_id"] = ""
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_resource_scope = el.find("ResourceScope")
    if child_resource_scope is not None:
        import capo_iam.types.workload_identity_resource_scope_type

        out["resource_scope"] = (
            capo_iam.types.workload_identity_resource_scope_type._deserialize_query(
                child_resource_scope
            )
        )
    else:
        import typing

        out["resource_scope"] = typing.cast(
            "capo_iam.types.workload_identity_resource_scope_type.WorkloadIdentityResourceScopeType",
            "",
        )
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    else:
        out["arn"] = ""
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    child_path_prefix = el.find("PathPrefix")
    if child_path_prefix is not None:
        out["path_prefix"] = str(child_path_prefix.text or "")
    child_path_pattern = el.find("PathPattern")
    if child_path_pattern is not None:
        out["path_pattern"] = str(child_path_pattern.text or "")
    else:
        out["path_pattern"] = ""
    child_attestation_policy = el.find("AttestationPolicy")
    if child_attestation_policy is not None:
        out["attestation_policy"] = str(child_attestation_policy.text or "")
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
