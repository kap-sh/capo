"""Generated from Smithy shape ``com.amazonaws.databrew#CreateRecipeJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.data_catalog_output_list
    import capo_databrew.types.database_output_list
    import capo_databrew.types.dataset_name
    import capo_databrew.types.encryption_key_arn
    import capo_databrew.types.encryption_mode
    import capo_databrew.types.job_name
    import capo_databrew.types.log_subscription
    import capo_databrew.types.max_capacity
    import capo_databrew.types.max_retries
    import capo_databrew.types.output_list
    import capo_databrew.types.project_name
    import capo_databrew.types.recipe_reference
    import capo_databrew.types.tag_map
    import capo_databrew.types.timeout


class CreateRecipeJobRequest(TypedDict, closed=True):
    dataset_name: NotRequired["capo_databrew.types.dataset_name.DatasetName"]
    """<p>The name of the dataset that this job processes.</p>"""
    encryption_key_arn: NotRequired[
        "capo_databrew.types.encryption_key_arn.EncryptionKeyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of an encryption key that is used to protect the job.</p>"""
    encryption_mode: NotRequired["capo_databrew.types.encryption_mode.EncryptionMode"]
    """<p>The encryption mode for the job, which can be one of the following:</p> <ul> <li> <p> <code>SSE-KMS</code> - Server-side encryption with keys managed by KMS.</p> </li> <li> <p> <code>SSE-S3</code> - Server-side encryption with keys managed by Amazon S3.</p> </li> </ul>"""
    name: "capo_databrew.types.job_name.JobName"
    """<p>A unique name for the job. Valid characters are alphanumeric (A-Z, a-z, 0-9), hyphen (-), period (.), and space.</p>"""
    log_subscription: NotRequired[
        "capo_databrew.types.log_subscription.LogSubscription"
    ]
    """<p>Enables or disables Amazon CloudWatch logging for the job. If logging is enabled, CloudWatch writes one log stream for each job run.</p>"""
    max_capacity: NotRequired["capo_databrew.types.max_capacity.MaxCapacity"]
    """<p>The maximum number of nodes that DataBrew can consume when the job processes data.</p>"""
    max_retries: NotRequired["capo_databrew.types.max_retries.MaxRetries"]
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
    """<p>Represents a list of JDBC database output objects which defines the output destination for a DataBrew recipe job to write to. </p>"""
    project_name: NotRequired["capo_databrew.types.project_name.ProjectName"]
    """<p>Either the name of an existing project, or a combination of a recipe and a dataset to associate with the recipe.</p>"""
    recipe_reference: NotRequired[
        "capo_databrew.types.recipe_reference.RecipeReference"
    ]
    role_arn: "capo_databrew.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags to apply to this job.</p>"""
    timeout: NotRequired["capo_databrew.types.timeout.Timeout"]
    """<p>The job's timeout in minutes. A job that attempts to run longer than this timeout period ends with a status of <code>TIMEOUT</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRecipeJobRequest) -> dict:
    out: dict = {}
    if "dataset_name" in value:
        out["DatasetName"] = value["dataset_name"]
    if "encryption_key_arn" in value:
        out["EncryptionKeyArn"] = value["encryption_key_arn"]
    if "encryption_mode" in value:
        import capo_databrew.types.encryption_mode

        out["EncryptionMode"] = capo_databrew.types.encryption_mode._serialize_json(
            value["encryption_mode"]
        )
    out["Name"] = value["name"]
    if "log_subscription" in value:
        import capo_databrew.types.log_subscription

        out["LogSubscription"] = capo_databrew.types.log_subscription._serialize_json(
            value["log_subscription"]
        )
    if "max_capacity" in value:
        out["MaxCapacity"] = value["max_capacity"]
    if "max_retries" in value:
        out["MaxRetries"] = value["max_retries"]
    if "outputs" in value:
        import capo_databrew.types.output_list

        out["Outputs"] = capo_databrew.types.output_list._serialize_json(
            value["outputs"]
        )
    if "data_catalog_outputs" in value:
        import capo_databrew.types.data_catalog_output_list

        out["DataCatalogOutputs"] = (
            capo_databrew.types.data_catalog_output_list._serialize_json(
                value["data_catalog_outputs"]
            )
        )
    if "database_outputs" in value:
        import capo_databrew.types.database_output_list

        out["DatabaseOutputs"] = (
            capo_databrew.types.database_output_list._serialize_json(
                value["database_outputs"]
            )
        )
    if "project_name" in value:
        out["ProjectName"] = value["project_name"]
    if "recipe_reference" in value:
        import capo_databrew.types.recipe_reference

        out["RecipeReference"] = capo_databrew.types.recipe_reference._serialize_json(
            value["recipe_reference"]
        )
    out["RoleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_databrew.types.tag_map

        out["Tags"] = capo_databrew.types.tag_map._serialize_json(value["tags"])
    if "timeout" in value:
        out["Timeout"] = value["timeout"]
    return out
