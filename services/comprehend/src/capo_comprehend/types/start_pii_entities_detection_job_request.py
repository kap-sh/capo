"""Generated from Smithy shape ``com.amazonaws.comprehend#StartPiiEntitiesDetectionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.client_request_token_string
    import capo_comprehend.types.iam_role_arn
    import capo_comprehend.types.input_data_config
    import capo_comprehend.types.job_name
    import capo_comprehend.types.language_code
    import capo_comprehend.types.output_data_config
    import capo_comprehend.types.pii_entities_detection_mode
    import capo_comprehend.types.redaction_config
    import capo_comprehend.types.tag_list


class StartPiiEntitiesDetectionJobRequest(TypedDict, closed=True):
    input_data_config: "capo_comprehend.types.input_data_config.InputDataConfig"
    """<p>The input properties for a PII entities detection job.</p>"""
    output_data_config: "capo_comprehend.types.output_data_config.OutputDataConfig"
    """<p>Provides conﬁguration parameters for the output of PII entity detection jobs.</p>"""
    mode: "capo_comprehend.types.pii_entities_detection_mode.PiiEntitiesDetectionMode"
    """<p>Specifies whether the output provides the locations (offsets) of PII entities or a file in which PII entities are redacted.</p>"""
    redaction_config: NotRequired[
        "capo_comprehend.types.redaction_config.RedactionConfig"
    ]
    """<p>Provides configuration parameters for PII entity redaction.</p> <p>This parameter is required if you set the <code>Mode</code> parameter to <code>ONLY_REDACTION</code>. In that case, you must provide a <code>RedactionConfig</code> definition that includes the <code>PiiEntityTypes</code> parameter.</p>"""
    data_access_role_arn: "capo_comprehend.types.iam_role_arn.IamRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data.</p>"""
    job_name: NotRequired["capo_comprehend.types.job_name.JobName"]
    """<p>The identifier of the job.</p>"""
    language_code: "capo_comprehend.types.language_code.LanguageCode"
    """<p>The language of the input documents. Enter the language code for English (en) or Spanish (es).</p>"""
    client_request_token: NotRequired[
        "capo_comprehend.types.client_request_token_string.ClientRequestTokenString"
    ]
    """<p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one.</p>"""
    tags: NotRequired["capo_comprehend.types.tag_list.TagList"]
    """<p>Tags to associate with the PII entities detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartPiiEntitiesDetectionJobRequest) -> dict:
    out: dict = {}
    import capo_comprehend.types.input_data_config

    out["InputDataConfig"] = (
        capo_comprehend.types.input_data_config._serialize_aws_json_1_1(
            value["input_data_config"]
        )
    )
    import capo_comprehend.types.output_data_config

    out["OutputDataConfig"] = (
        capo_comprehend.types.output_data_config._serialize_aws_json_1_1(
            value["output_data_config"]
        )
    )
    import capo_comprehend.types.pii_entities_detection_mode

    out["Mode"] = (
        capo_comprehend.types.pii_entities_detection_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    )
    if "redaction_config" in value:
        import capo_comprehend.types.redaction_config

        out["RedactionConfig"] = (
            capo_comprehend.types.redaction_config._serialize_aws_json_1_1(
                value["redaction_config"]
            )
        )
    out["DataAccessRoleArn"] = value["data_access_role_arn"]
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    import capo_comprehend.types.language_code

    out["LanguageCode"] = capo_comprehend.types.language_code._serialize_aws_json_1_1(
        value["language_code"]
    )
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "tags" in value:
        import capo_comprehend.types.tag_list

        out["Tags"] = capo_comprehend.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartPiiEntitiesDetectionJobRequest) -> dict:
    out: dict = {}
    import capo_comprehend.types.input_data_config

    out["InputDataConfig"] = capo_comprehend.types.input_data_config._serialize_cbor(
        value["input_data_config"]
    )
    import capo_comprehend.types.output_data_config

    out["OutputDataConfig"] = capo_comprehend.types.output_data_config._serialize_cbor(
        value["output_data_config"]
    )
    import capo_comprehend.types.pii_entities_detection_mode

    out["Mode"] = capo_comprehend.types.pii_entities_detection_mode._serialize_cbor(
        value["mode"]
    )
    if "redaction_config" in value:
        import capo_comprehend.types.redaction_config

        out["RedactionConfig"] = capo_comprehend.types.redaction_config._serialize_cbor(
            value["redaction_config"]
        )
    out["DataAccessRoleArn"] = value["data_access_role_arn"]
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    import capo_comprehend.types.language_code

    out["LanguageCode"] = capo_comprehend.types.language_code._serialize_cbor(
        value["language_code"]
    )
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "tags" in value:
        import capo_comprehend.types.tag_list

        out["Tags"] = capo_comprehend.types.tag_list._serialize_cbor(value["tags"])
    return out
