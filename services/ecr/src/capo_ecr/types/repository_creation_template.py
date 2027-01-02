"""Generated from Smithy shape ``com.amazonaws.ecr#RepositoryCreationTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.custom_role_arn
    import capo_ecr.types.date
    import capo_ecr.types.encryption_configuration_for_repository_creation_template
    import capo_ecr.types.image_tag_mutability
    import capo_ecr.types.image_tag_mutability_exclusion_filters
    import capo_ecr.types.lifecycle_policy_text_for_repository_creation_template
    import capo_ecr.types.prefix
    import capo_ecr.types.rct_applied_for_list
    import capo_ecr.types.repository_policy_text
    import capo_ecr.types.repository_template_description
    import capo_ecr.types.tag_list


class RepositoryCreationTemplate(TypedDict, closed=True):
    prefix: NotRequired["capo_ecr.types.prefix.Prefix"]
    """<p>The repository namespace prefix associated with the repository creation template.</p>"""
    description: NotRequired[
        "capo_ecr.types.repository_template_description.RepositoryTemplateDescription"
    ]
    """<p>The description associated with the repository creation template.</p>"""
    encryption_configuration: NotRequired[
        "capo_ecr.types.encryption_configuration_for_repository_creation_template.EncryptionConfigurationForRepositoryCreationTemplate"
    ]
    """<p>The encryption configuration associated with the repository creation template.</p>"""
    resource_tags: NotRequired["capo_ecr.types.tag_list.TagList"]
    """<p>The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>"""
    image_tag_mutability: NotRequired[
        "capo_ecr.types.image_tag_mutability.ImageTagMutability"
    ]
    """<p>The tag mutability setting for the repository. If this parameter is omitted, the default setting of <code>MUTABLE</code> will be used which will allow image tags to be overwritten. If <code>IMMUTABLE</code> is specified, all image tags within the repository will be immutable which will prevent them from being overwritten.</p>"""
    image_tag_mutability_exclusion_filters: NotRequired[
        "capo_ecr.types.image_tag_mutability_exclusion_filters.ImageTagMutabilityExclusionFilters"
    ]
    """<p>A list of filters that specify which image tags are excluded from the repository creation template's image tag mutability setting.</p>"""
    repository_policy: NotRequired[
        "capo_ecr.types.repository_policy_text.RepositoryPolicyText"
    ]
    """<p>The repository policy to apply to repositories created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. </p>"""
    lifecycle_policy: NotRequired[
        "capo_ecr.types.lifecycle_policy_text_for_repository_creation_template.LifecyclePolicyTextForRepositoryCreationTemplate"
    ]
    """<p>The lifecycle policy to use for repositories created using the template.</p>"""
    applied_for: NotRequired["capo_ecr.types.rct_applied_for_list.RCTAppliedForList"]
    """<p>A list of enumerable Strings representing the repository creation scenarios that this template will apply towards. The supported scenarios are PULL_THROUGH_CACHE, REPLICATION, and CREATE_ON_PUSH</p>"""
    custom_role_arn: NotRequired["capo_ecr.types.custom_role_arn.CustomRoleArn"]
    """<p>The ARN of the role to be assumed by Amazon ECR. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template.</p>"""
    created_at: NotRequired["capo_ecr.types.date.Date"]
    """<p>The date and time, in JavaScript date format, when the repository creation template was created.</p>"""
    updated_at: NotRequired["capo_ecr.types.date.Date"]
    """<p>The date and time, in JavaScript date format, when the repository creation template was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RepositoryCreationTemplate:
    out: RepositoryCreationTemplate = {}  # type: ignore[typeddict-item]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("encryptionConfiguration") is not None:
        import capo_ecr.types.encryption_configuration_for_repository_creation_template

        out["encryption_configuration"] = (
            capo_ecr.types.encryption_configuration_for_repository_creation_template._deserialize_aws_json_1_1(
                data["encryptionConfiguration"]
            )
        )
    if data.get("resourceTags") is not None:
        import capo_ecr.types.tag_list

        out["resource_tags"] = capo_ecr.types.tag_list._deserialize_aws_json_1_1(
            data["resourceTags"]
        )
    if data.get("imageTagMutability") is not None:
        import capo_ecr.types.image_tag_mutability

        out["image_tag_mutability"] = (
            capo_ecr.types.image_tag_mutability._deserialize_aws_json_1_1(
                data["imageTagMutability"]
            )
        )
    if data.get("imageTagMutabilityExclusionFilters") is not None:
        import capo_ecr.types.image_tag_mutability_exclusion_filters

        out["image_tag_mutability_exclusion_filters"] = (
            capo_ecr.types.image_tag_mutability_exclusion_filters._deserialize_aws_json_1_1(
                data["imageTagMutabilityExclusionFilters"]
            )
        )
    if data.get("repositoryPolicy") is not None:
        out["repository_policy"] = data["repositoryPolicy"]
    if data.get("lifecyclePolicy") is not None:
        out["lifecycle_policy"] = data["lifecyclePolicy"]
    if data.get("appliedFor") is not None:
        import capo_ecr.types.rct_applied_for_list

        out["applied_for"] = (
            capo_ecr.types.rct_applied_for_list._deserialize_aws_json_1_1(
                data["appliedFor"]
            )
        )
    if data.get("customRoleArn") is not None:
        out["custom_role_arn"] = data["customRoleArn"]
    if data.get("createdAt") is not None:
        import capo_ecr.types.date

        out["created_at"] = capo_ecr.types.date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_ecr.types.date

        out["updated_at"] = capo_ecr.types.date._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    return out
