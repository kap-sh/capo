"""Generated from Smithy shape ``com.amazonaws.databrew#DescribeJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.created_by
    import capo_databrew.types.data_catalog_output_list
    import capo_databrew.types.database_output_list
    import capo_databrew.types.dataset_name
    import capo_databrew.types.date
    import capo_databrew.types.encryption_key_arn
    import capo_databrew.types.encryption_mode
    import capo_databrew.types.job_name
    import capo_databrew.types.job_sample
    import capo_databrew.types.job_type
    import capo_databrew.types.last_modified_by
    import capo_databrew.types.log_subscription
    import capo_databrew.types.max_capacity
    import capo_databrew.types.max_retries
    import capo_databrew.types.output_list
    import capo_databrew.types.profile_configuration
    import capo_databrew.types.project_name
    import capo_databrew.types.recipe_reference
    import capo_databrew.types.tag_map
    import capo_databrew.types.timeout
    import capo_databrew.types.validation_configuration_list


class DescribeJobResponse(TypedDict, closed=True):
    create_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the job was created.</p>"""
    created_by: NotRequired["capo_databrew.types.created_by.CreatedBy"]
    """<p>The identifier (user name) of the user associated with the creation of the job.</p>"""
    dataset_name: NotRequired["capo_databrew.types.dataset_name.DatasetName"]
    """<p>The dataset that the job acts upon.</p>"""
    encryption_key_arn: NotRequired[
        "capo_databrew.types.encryption_key_arn.EncryptionKeyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of an encryption key that is used to protect the job.</p>"""
    encryption_mode: NotRequired["capo_databrew.types.encryption_mode.EncryptionMode"]
    """<p>The encryption mode for the job, which can be one of the following:</p> <ul> <li> <p> <code>SSE-KMS</code> - Server-side encryption with keys managed by KMS.</p> </li> <li> <p> <code>SSE-S3</code> - Server-side encryption with keys managed by Amazon S3.</p> </li> </ul>"""
    name: "capo_databrew.types.job_name.JobName"
    """<p>The name of the job.</p>"""
    type: NotRequired["capo_databrew.types.job_type.JobType"]
    """<p>The job type, which must be one of the following:</p> <ul> <li> <p> <code>PROFILE</code> - The job analyzes the dataset to determine its size, data types, data distribution, and more.</p> </li> <li> <p> <code>RECIPE</code> - The job applies one or more transformations to a dataset.</p> </li> </ul>"""
    last_modified_by: NotRequired["capo_databrew.types.last_modified_by.LastModifiedBy"]
    """<p>The identifier (user name) of the user who last modified the job.</p>"""
    last_modified_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the job was last modified.</p>"""
    log_subscription: NotRequired[
        "capo_databrew.types.log_subscription.LogSubscription"
    ]
    """<p>Indicates whether Amazon CloudWatch logging is enabled for this job.</p>"""
    max_capacity: "capo_databrew.types.max_capacity.MaxCapacity"
    """<p>The maximum number of compute nodes that DataBrew can consume when the job processes data.</p>"""
    max_retries: "capo_databrew.types.max_retries.MaxRetries"
    """<p>The maximum number of times to retry the job after a job run fails.</p>"""
    outputs: NotRequired["capo_databrew.types.output_list.OutputList"]
    """<p>One or more artifacts that represent the output from running the job.</p>"""
    data_catalog_outputs: NotRequired[
        "capo_databrew.types.data_catalog_output_list.DataCatalogOutputList"
    ]
    """<p>One or more artifacts that represent the Glue Data Catalog output from running the job.</p>"""
    database_outputs: NotRequired[
        "capo_databrew.types.database_output_list.DatabaseOutputList"
    ]
    """<p>Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write into.</p>"""
    project_name: NotRequired["capo_databrew.types.project_name.ProjectName"]
    """<p>The DataBrew project associated with this job.</p>"""
    profile_configuration: NotRequired[
        "capo_databrew.types.profile_configuration.ProfileConfiguration"
    ]
    """<p>Configuration for profile jobs. Used to select columns, do evaluations, and override default parameters of evaluations. When configuration is null, the profile job will run with default settings.</p>"""
    validation_configurations: NotRequired[
        "capo_databrew.types.validation_configuration_list.ValidationConfigurationList"
    ]
    """<p>List of validation configurations that are applied to the profile job.</p>"""
    recipe_reference: NotRequired[
        "capo_databrew.types.recipe_reference.RecipeReference"
    ]
    resource_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the job.</p>"""
    role_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags associated with this job.</p>"""
    timeout: "capo_databrew.types.timeout.Timeout"
    """<p>The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of <code>TIMEOUT</code>.</p>"""
    job_sample: NotRequired["capo_databrew.types.job_sample.JobSample"]
    """<p>Sample configuration for profile jobs only. Determines the number of rows on which the profile job will be executed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobResponse:
    out: DescribeJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreateDate") is not None:
        import capo_databrew.types.date

        out["create_date"] = capo_databrew.types.date._deserialize_json(
            data["CreateDate"]
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    if data.get("EncryptionMode") is not None:
        import capo_databrew.types.encryption_mode

        out["encryption_mode"] = capo_databrew.types.encryption_mode._deserialize_json(
            data["EncryptionMode"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Type") is not None:
        import capo_databrew.types.job_type

        out["type"] = capo_databrew.types.job_type._deserialize_json(data["Type"])
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("LastModifiedDate") is not None:
        import capo_databrew.types.date

        out["last_modified_date"] = capo_databrew.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("LogSubscription") is not None:
        import capo_databrew.types.log_subscription

        out["log_subscription"] = (
            capo_databrew.types.log_subscription._deserialize_json(
                data["LogSubscription"]
            )
        )
    if data.get("MaxCapacity") is not None:
        out["max_capacity"] = data["MaxCapacity"]
    else:
        out["max_capacity"] = 0
    if data.get("MaxRetries") is not None:
        out["max_retries"] = data["MaxRetries"]
    else:
        out["max_retries"] = 0
    if data.get("Outputs") is not None:
        import capo_databrew.types.output_list

        out["outputs"] = capo_databrew.types.output_list._deserialize_json(
            data["Outputs"]
        )
    if data.get("DataCatalogOutputs") is not None:
        import capo_databrew.types.data_catalog_output_list

        out["data_catalog_outputs"] = (
            capo_databrew.types.data_catalog_output_list._deserialize_json(
                data["DataCatalogOutputs"]
            )
        )
    if data.get("DatabaseOutputs") is not None:
        import capo_databrew.types.database_output_list

        out["database_outputs"] = (
            capo_databrew.types.database_output_list._deserialize_json(
                data["DatabaseOutputs"]
            )
        )
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("ProfileConfiguration") is not None:
        import capo_databrew.types.profile_configuration

        out["profile_configuration"] = (
            capo_databrew.types.profile_configuration._deserialize_json(
                data["ProfileConfiguration"]
            )
        )
    if data.get("ValidationConfigurations") is not None:
        import capo_databrew.types.validation_configuration_list

        out["validation_configurations"] = (
            capo_databrew.types.validation_configuration_list._deserialize_json(
                data["ValidationConfigurations"]
            )
        )
    if data.get("RecipeReference") is not None:
        import capo_databrew.types.recipe_reference

        out["recipe_reference"] = (
            capo_databrew.types.recipe_reference._deserialize_json(
                data["RecipeReference"]
            )
        )
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Tags") is not None:
        import capo_databrew.types.tag_map

        out["tags"] = capo_databrew.types.tag_map._deserialize_json(data["Tags"])
    if data.get("Timeout") is not None:
        out["timeout"] = data["Timeout"]
    else:
        out["timeout"] = 0
    if data.get("JobSample") is not None:
        import capo_databrew.types.job_sample

        out["job_sample"] = capo_databrew.types.job_sample._deserialize_json(
            data["JobSample"]
        )
    return out
