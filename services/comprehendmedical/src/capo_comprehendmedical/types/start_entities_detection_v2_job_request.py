"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#StartEntitiesDetectionV2JobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.client_request_token_string
    import capo_comprehendmedical.types.iam_role_arn
    import capo_comprehendmedical.types.input_data_config
    import capo_comprehendmedical.types.job_name
    import capo_comprehendmedical.types.kms_key
    import capo_comprehendmedical.types.language_code
    import capo_comprehendmedical.types.output_data_config


class StartEntitiesDetectionV2JobRequest(TypedDict, closed=True):
    input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig"
    """<p>The input configuration that specifies the format and location of the input data for the job.</p>"""
    output_data_config: (
        "capo_comprehendmedical.types.output_data_config.OutputDataConfig"
    )
    """<p>The output configuration that specifies where to send the output files.</p>"""
    data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn"
    """<p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. For more information, see <a href="https://docs.aws.amazon.com/comprehend/latest/dg/access-control-managing-permissions-med.html#auth-role-permissions-med">Role-Based Permissions Required for Asynchronous Operations</a>.</p>"""
    job_name: NotRequired["capo_comprehendmedical.types.job_name.JobName"]
    """<p>The identifier of the job.</p>"""
    client_request_token: NotRequired[
        "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
    ]
    """<p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one for you.</p>"""
    kms_key: NotRequired["capo_comprehendmedical.types.kms_key.KMSKey"]
    """<p>An AWS Key Management Service key to encrypt your output files. If you do not specify a key, the files are written in plain text.</p>"""
    language_code: "capo_comprehendmedical.types.language_code.LanguageCode"
    """<p>The language of the input documents. All documents must be in the same language. Amazon Comprehend Medical processes files in US English (en).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartEntitiesDetectionV2JobRequest) -> dict:
    out: dict = {}
    import capo_comprehendmedical.types.input_data_config

    out["InputDataConfig"] = (
        capo_comprehendmedical.types.input_data_config._serialize_aws_json_1_1(
            value["input_data_config"]
        )
    )
    import capo_comprehendmedical.types.output_data_config

    out["OutputDataConfig"] = (
        capo_comprehendmedical.types.output_data_config._serialize_aws_json_1_1(
            value["output_data_config"]
        )
    )
    out["DataAccessRoleArn"] = value["data_access_role_arn"]
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "kms_key" in value:
        out["KMSKey"] = value["kms_key"]
    import capo_comprehendmedical.types.language_code

    out["LanguageCode"] = (
        capo_comprehendmedical.types.language_code._serialize_aws_json_1_1(
            value["language_code"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartEntitiesDetectionV2JobRequest) -> dict:
    out: dict = {}
    import capo_comprehendmedical.types.input_data_config

    out["InputDataConfig"] = (
        capo_comprehendmedical.types.input_data_config._serialize_cbor(
            value["input_data_config"]
        )
    )
    import capo_comprehendmedical.types.output_data_config

    out["OutputDataConfig"] = (
        capo_comprehendmedical.types.output_data_config._serialize_cbor(
            value["output_data_config"]
        )
    )
    out["DataAccessRoleArn"] = value["data_access_role_arn"]
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "kms_key" in value:
        out["KMSKey"] = value["kms_key"]
    import capo_comprehendmedical.types.language_code

    out["LanguageCode"] = capo_comprehendmedical.types.language_code._serialize_cbor(
        value["language_code"]
    )
    return out
