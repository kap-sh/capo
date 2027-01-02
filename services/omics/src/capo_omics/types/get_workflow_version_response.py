"""Generated from Smithy shape ``com.amazonaws.omics#GetWorkflowVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.accelerators
    import capo_omics.types.container_registry_map
    import capo_omics.types.definition_repository_details
    import capo_omics.types.readme_path
    import capo_omics.types.readme_s3_presigned_url
    import capo_omics.types.storage_type
    import capo_omics.types.tag_map
    import capo_omics.types.workflow_bucket_owner_id
    import capo_omics.types.workflow_definition
    import capo_omics.types.workflow_digest
    import capo_omics.types.workflow_engine
    import capo_omics.types.workflow_id
    import capo_omics.types.workflow_main
    import capo_omics.types.workflow_metadata
    import capo_omics.types.workflow_parameter_template
    import capo_omics.types.workflow_profile_list
    import capo_omics.types.workflow_profile_parameter_templates
    import capo_omics.types.workflow_status
    import capo_omics.types.workflow_status_message
    import capo_omics.types.workflow_timestamp
    import capo_omics.types.workflow_type
    import capo_omics.types.workflow_uuid
    import capo_omics.types.workflow_version_arn
    import capo_omics.types.workflow_version_description
    import capo_omics.types.workflow_version_name


class GetWorkflowVersionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.workflow_version_arn.WorkflowVersionArn"]
    """<p>ARN of the workflow version.</p>"""
    workflow_id: NotRequired["capo_omics.types.workflow_id.WorkflowId"]
    """<p>The workflow's ID.</p>"""
    version_name: NotRequired[
        "capo_omics.types.workflow_version_name.WorkflowVersionName"
    ]
    """<p>The workflow version name.</p>"""
    accelerators: NotRequired["capo_omics.types.accelerators.Accelerators"]
    """<p>The accelerator for this workflow version.</p>"""
    creation_time: NotRequired["capo_omics.types.workflow_timestamp.WorkflowTimestamp"]
    """<p>When the workflow version was created.</p>"""
    description: NotRequired[
        "capo_omics.types.workflow_version_description.WorkflowVersionDescription"
    ]
    """<p>Description of the workflow version.</p>"""
    definition: NotRequired["capo_omics.types.workflow_definition.WorkflowDefinition"]
    """<p>Definition of the workflow version.</p>"""
    digest: NotRequired["capo_omics.types.workflow_digest.WorkflowDigest"]
    """<p>The workflow version's digest.</p>"""
    engine: NotRequired["capo_omics.types.workflow_engine.WorkflowEngine"]
    """<p>The workflow engine for this workflow version.</p>"""
    main: NotRequired["capo_omics.types.workflow_main.WorkflowMain"]
    """<p>The path of the main definition file for the workflow.</p>"""
    metadata: NotRequired["capo_omics.types.workflow_metadata.WorkflowMetadata"]
    """<p>The metadata for the workflow version.</p>"""
    parameter_template: NotRequired[
        "capo_omics.types.workflow_parameter_template.WorkflowParameterTemplate"
    ]
    """<p>The parameter template for the workflow version.</p>"""
    status: NotRequired["capo_omics.types.workflow_status.WorkflowStatus"]
    """<p>The workflow version status</p>"""
    status_message: NotRequired[
        "capo_omics.types.workflow_status_message.WorkflowStatusMessage"
    ]
    """<p>The workflow version status message</p>"""
    storage_type: NotRequired["capo_omics.types.storage_type.StorageType"]
    """<p>The default storage type for the run.</p>"""
    storage_capacity: NotRequired["int"]
    """<p>The default run storage capacity for static storage.</p>"""
    type: NotRequired["capo_omics.types.workflow_type.WorkflowType"]
    """<p>The workflow version type</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>The workflow version tags</p>"""
    uuid: NotRequired["capo_omics.types.workflow_uuid.WorkflowUuid"]
    """<p>The universally unique identifier (UUID) value for this workflow version</p>"""
    workflow_bucket_owner_id: NotRequired[
        "capo_omics.types.workflow_bucket_owner_id.WorkflowBucketOwnerId"
    ]
    """<p>Amazon Web Services Id of the owner of the bucket.</p>"""
    container_registry_map: NotRequired[
        "capo_omics.types.container_registry_map.ContainerRegistryMap"
    ]
    """<p>The registry map that this workflow version uses.</p>"""
    readme: NotRequired["capo_omics.types.readme_s3_presigned_url.ReadmeS3PresignedUrl"]
    """<p>The README content for the workflow version, providing documentation and usage information specific to this version.</p>"""
    definition_repository_details: NotRequired[
        "capo_omics.types.definition_repository_details.DefinitionRepositoryDetails"
    ]
    """<p>Details about the source code repository that hosts the workflow version definition files.</p>"""
    readme_path: NotRequired["capo_omics.types.readme_path.ReadmePath"]
    """<p>The path to the workflow version README markdown file within the repository. This file provides documentation and usage information for the workflow. If not specified, the <code>README.md</code> file from the root directory of the repository will be used.</p>"""
    profiles: NotRequired["capo_omics.types.workflow_profile_list.WorkflowProfileList"]
    """<p>The list of Nextflow profiles that are available for this workflow version. Profiles allow you to select predefined configuration settings at runtime.</p>"""
    profile_parameter_templates: NotRequired[
        "capo_omics.types.workflow_profile_parameter_templates.WorkflowProfileParameterTemplates"
    ]
    """<p>A mapping of profile names to their parameter templates. Each profile defines its own set of parameters that you can use when starting a run with that profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkflowVersionResponse:
    out: GetWorkflowVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("workflowId") is not None:
        out["workflow_id"] = data["workflowId"]
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    if data.get("accelerators") is not None:
        out["accelerators"] = data["accelerators"]
    if data.get("creationTime") is not None:
        import capo_omics.types.workflow_timestamp

        out["creation_time"] = capo_omics.types.workflow_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("definition") is not None:
        out["definition"] = data["definition"]
    if data.get("digest") is not None:
        out["digest"] = data["digest"]
    if data.get("engine") is not None:
        out["engine"] = data["engine"]
    if data.get("main") is not None:
        out["main"] = data["main"]
    if data.get("metadata") is not None:
        import capo_omics.types.workflow_metadata

        out["metadata"] = capo_omics.types.workflow_metadata._deserialize_json(
            data["metadata"]
        )
    if data.get("parameterTemplate") is not None:
        import capo_omics.types.workflow_parameter_template

        out["parameter_template"] = (
            capo_omics.types.workflow_parameter_template._deserialize_json(
                data["parameterTemplate"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("storageType") is not None:
        out["storage_type"] = data["storageType"]
    if data.get("storageCapacity") is not None:
        out["storage_capacity"] = data["storageCapacity"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    if data.get("uuid") is not None:
        out["uuid"] = data["uuid"]
    if data.get("workflowBucketOwnerId") is not None:
        out["workflow_bucket_owner_id"] = data["workflowBucketOwnerId"]
    if data.get("containerRegistryMap") is not None:
        import capo_omics.types.container_registry_map

        out["container_registry_map"] = (
            capo_omics.types.container_registry_map._deserialize_json(
                data["containerRegistryMap"]
            )
        )
    if data.get("readme") is not None:
        out["readme"] = data["readme"]
    if data.get("definitionRepositoryDetails") is not None:
        import capo_omics.types.definition_repository_details

        out["definition_repository_details"] = (
            capo_omics.types.definition_repository_details._deserialize_json(
                data["definitionRepositoryDetails"]
            )
        )
    if data.get("readmePath") is not None:
        out["readme_path"] = data["readmePath"]
    if data.get("profiles") is not None:
        import capo_omics.types.workflow_profile_list

        out["profiles"] = capo_omics.types.workflow_profile_list._deserialize_json(
            data["profiles"]
        )
    if data.get("profileParameterTemplates") is not None:
        import capo_omics.types.workflow_profile_parameter_templates

        out["profile_parameter_templates"] = (
            capo_omics.types.workflow_profile_parameter_templates._deserialize_json(
                data["profileParameterTemplates"]
            )
        )
    return out
