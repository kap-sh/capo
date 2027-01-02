"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.policy_document_type
    import capo_iam.types.tag_list_type
    import capo_iam.types.workload_identity_description_type
    import capo_iam.types.workload_identity_path_prefix_type
    import capo_iam.types.workload_identity_resource_scope_type
    import capo_iam.types.workload_identity_template_definition_type
    import capo_iam.types.workload_identity_template_name_type
    import capo_iam.types.workload_identity_template_path_pattern_type


class CreateWorkloadIdentityTemplateRequest(TypedDict, closed=True):
    name: NotRequired[
        "capo_iam.types.workload_identity_template_name_type.WorkloadIdentityTemplateNameType"
    ]
    """<p>The name of the template. It is the leaf of the template's own resource ARN and it does not appear in any rendered identifier.</p> <p>Required in direct authoring mode, and forbidden in template definition mode.</p>"""
    description: NotRequired[
        "capo_iam.types.workload_identity_description_type.WorkloadIdentityDescriptionType"
    ]
    """<p>A description of the template. If you omit it, the template carries no description and responses omit the <code>Description</code> element.</p> <p>Forbidden in template definition mode.</p>"""
    resource_scope: NotRequired[
        "capo_iam.types.workload_identity_resource_scope_type.WorkloadIdentityResourceScopeType"
    ]
    """<p>The scope the template is created at. An <code>ORGANIZATION</code>-scoped template belongs to your organization. If you do not include this parameter, it defaults to <code>ACCOUNT</code>.</p> <p>An <code>ORGANIZATION</code>-scoped template must reference an organization-scoped provider. An <code>ACCOUNT</code>-scoped template can reference an account-scoped provider in your account or an organization-scoped provider in your organization.</p> <p>Forbidden in template definition mode.</p>"""
    workload_identity_provider_arn: NotRequired["capo_iam.types.arn_type.arnType"]
    """<p>The Amazon Resource Name (ARN) of the workload identity provider to create the template under.</p> <p>Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition.</p>"""
    path_prefix: NotRequired[
        "capo_iam.types.workload_identity_path_prefix_type.WorkloadIdentityPathPrefixType"
    ]
    """<p>The namespace between the provider's naming root and the rendered pattern. Segments only, with no leading slash, no trailing slash and no empty segment.</p> <p>Forbidden in template definition mode.</p>"""
    path_pattern: NotRequired[
        "capo_iam.types.workload_identity_template_path_pattern_type.WorkloadIdentityTemplatePathPatternType"
    ]
    """<p>The pattern that workload identifiers are rendered from. For the pattern grammar, and for the checks the regular expression cannot express, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplatePathPatternType.html">WorkloadIdentityTemplatePathPatternType</a>.</p> <p>Required in direct authoring mode, and forbidden in template definition mode, where the service renders it from the definition.</p>"""
    attestation_policy: NotRequired[
        "capo_iam.types.policy_document_type.policyDocumentType"
    ]
    """<p>The attestation policy that decides which workloads can be attested through the template. A policy supplied here is equivalent to one supplied later by <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutWorkloadIdentityTemplateAttestationPolicy.html">PutWorkloadIdentityTemplateAttestationPolicy</a>.</p> <p>Forbidden in template definition mode, where the service renders the policy from the definition.</p>"""
    tags: NotRequired["capo_iam.types.tag_list_type.tagListType"]
    """<p>A list of tags that you want to attach to the new template. Each tag consists of a key name and an associated value. Tag keys are case sensitive, and two tag keys that differ only in case are rejected with <code>InvalidInputException</code>. For more information about tagging, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html">Tagging IAM resources</a> in the <i>IAM User Guide</i>.</p> <p> <code>Tags</code> is accepted in both modes. A template definition never carries tags of its own.</p> <note> <p>If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is not created.</p> </note>"""
    template_definition: NotRequired[
        "capo_iam.types.workload_identity_template_definition_type.WorkloadIdentityTemplateDefinitionType"
    ]
    """<p>The service-owned definition to render the template from, carrying only the values that definition leaves open. For the values a definition leaves open and the name of each, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityTemplateDefinitionType.html">WorkloadIdentityTemplateDefinitionType</a>.</p> <p>Supplying this parameter selects template definition mode. It is forbidden in direct authoring mode.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateWorkloadIdentityTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "resource_scope" in value:
        import capo_iam.types.workload_identity_resource_scope_type

        capo_iam.types.workload_identity_resource_scope_type._serialize_query(
            value["resource_scope"], pairs, f"{key_prefix}ResourceScope"
        )
    if "workload_identity_provider_arn" in value:
        pairs.append(
            (
                f"{key_prefix}WorkloadIdentityProviderArn",
                str(value["workload_identity_provider_arn"]),
            )
        )
    if "path_prefix" in value:
        pairs.append((f"{key_prefix}PathPrefix", str(value["path_prefix"])))
    if "path_pattern" in value:
        pairs.append((f"{key_prefix}PathPattern", str(value["path_pattern"])))
    if "attestation_policy" in value:
        pairs.append(
            (f"{key_prefix}AttestationPolicy", str(value["attestation_policy"]))
        )
    if "tags" in value:
        import capo_iam.types.tag_list_type

        capo_iam.types.tag_list_type._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "template_definition" in value:
        import capo_iam.types.workload_identity_template_definition_type

        capo_iam.types.workload_identity_template_definition_type._serialize_query(
            value["template_definition"], pairs, f"{key_prefix}TemplateDefinition"
        )
