"""Generated from Smithy shape ``com.amazonaws.emr#StartNotebookExecutionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.environment_variables_map
    import capo_emr.types.execution_engine_config
    import capo_emr.types.notebook_s3_location_from_input
    import capo_emr.types.output_notebook_format
    import capo_emr.types.output_notebook_s3_location_from_input
    import capo_emr.types.tag_list
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256


class StartNotebookExecutionInput(TypedDict, closed=True):
    editor_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The unique identifier of the Amazon EMR Notebook to use for notebook execution.</p>"""
    relative_path: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The path and file name of the notebook file for this execution, relative to the path specified for the Amazon EMR Notebook. For example, if you specify a path of <code>s3://MyBucket/MyNotebooks</code> when you create an Amazon EMR Notebook for a notebook with an ID of <code>e-ABCDEFGHIJK1234567890ABCD</code> (the <code>EditorID</code> of this request), and you specify a <code>RelativePath</code> of <code>my_notebook_executions/notebook_execution.ipynb</code>, the location of the file for the notebook execution is <code>s3://MyBucket/MyNotebooks/e-ABCDEFGHIJK1234567890ABCD/my_notebook_executions/notebook_execution.ipynb</code>.</p>"""
    notebook_execution_name: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>An optional name for the notebook execution.</p>"""
    notebook_params: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>Input parameters in JSON format passed to the Amazon EMR Notebook at runtime for execution.</p>"""
    execution_engine: NotRequired[
        "capo_emr.types.execution_engine_config.ExecutionEngineConfig"
    ]
    """<p>Specifies the execution engine (cluster) that runs the notebook execution.</p>"""
    service_role: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The name or ARN of the IAM role that is used as the service role for Amazon EMR (the Amazon EMR role) for the notebook execution.</p>"""
    notebook_instance_security_group_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The unique identifier of the Amazon EC2 security group to associate with the Amazon EMR Notebook for this notebook execution.</p>"""
    tags: NotRequired["capo_emr.types.tag_list.TagList"]
    """<p>A list of tags associated with a notebook execution. Tags are user-defined key-value pairs that consist of a required key string with a maximum of 128 characters and an optional value string with a maximum of 256 characters.</p>"""
    notebook_s3_location: NotRequired[
        "capo_emr.types.notebook_s3_location_from_input.NotebookS3LocationFromInput"
    ]
    """<p>The Amazon S3 location for the notebook execution input.</p>"""
    output_notebook_s3_location: NotRequired[
        "capo_emr.types.output_notebook_s3_location_from_input.OutputNotebookS3LocationFromInput"
    ]
    """<p>The Amazon S3 location for the notebook execution output.</p>"""
    output_notebook_format: NotRequired[
        "capo_emr.types.output_notebook_format.OutputNotebookFormat"
    ]
    """<p>The output format for the notebook execution.</p>"""
    environment_variables: NotRequired[
        "capo_emr.types.environment_variables_map.EnvironmentVariablesMap"
    ]
    """<p>The environment variables associated with the notebook execution.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartNotebookExecutionInput) -> dict:
    out: dict = {}
    if "editor_id" in value:
        out["EditorId"] = value["editor_id"]
    if "relative_path" in value:
        out["RelativePath"] = value["relative_path"]
    if "notebook_execution_name" in value:
        out["NotebookExecutionName"] = value["notebook_execution_name"]
    if "notebook_params" in value:
        out["NotebookParams"] = value["notebook_params"]
    if "execution_engine" in value:
        import capo_emr.types.execution_engine_config

        out["ExecutionEngine"] = (
            capo_emr.types.execution_engine_config._serialize_aws_json_1_1(
                value["execution_engine"]
            )
        )
    if "service_role" in value:
        out["ServiceRole"] = value["service_role"]
    if "notebook_instance_security_group_id" in value:
        out["NotebookInstanceSecurityGroupId"] = value[
            "notebook_instance_security_group_id"
        ]
    if "tags" in value:
        import capo_emr.types.tag_list

        out["Tags"] = capo_emr.types.tag_list._serialize_aws_json_1_1(value["tags"])
    if "notebook_s3_location" in value:
        import capo_emr.types.notebook_s3_location_from_input

        out["NotebookS3Location"] = (
            capo_emr.types.notebook_s3_location_from_input._serialize_aws_json_1_1(
                value["notebook_s3_location"]
            )
        )
    if "output_notebook_s3_location" in value:
        import capo_emr.types.output_notebook_s3_location_from_input

        out["OutputNotebookS3Location"] = (
            capo_emr.types.output_notebook_s3_location_from_input._serialize_aws_json_1_1(
                value["output_notebook_s3_location"]
            )
        )
    if "output_notebook_format" in value:
        import capo_emr.types.output_notebook_format

        out["OutputNotebookFormat"] = (
            capo_emr.types.output_notebook_format._serialize_aws_json_1_1(
                value["output_notebook_format"]
            )
        )
    if "environment_variables" in value:
        import capo_emr.types.environment_variables_map

        out["EnvironmentVariables"] = (
            capo_emr.types.environment_variables_map._serialize_aws_json_1_1(
                value["environment_variables"]
            )
        )
    return out
