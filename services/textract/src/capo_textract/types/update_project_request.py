"""Generated from Smithy shape ``com.amazonaws.textract#UpdateProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.custom_configuration
    import capo_textract.types.encryption_configuration
    import capo_textract.types.extraction_configuration
    import capo_textract.types.generative_configuration
    import capo_textract.types.project_arn
    import capo_textract.types.project_description
    import capo_textract.types.sensitive_data_configuration
    import capo_textract.types.splitter_configuration


class UpdateProjectRequest(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project to update.</p>"""
    project_description: NotRequired[
        "capo_textract.types.project_description.ProjectDescription"
    ]
    """<p>The updated description of the project.</p>"""
    extraction_configuration: NotRequired[
        "capo_textract.types.extraction_configuration.ExtractionConfiguration"
    ]
    """<p>The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format. Replaces the stored extraction configuration.</p>"""
    generative_configuration: NotRequired[
        "capo_textract.types.generative_configuration.GenerativeConfiguration"
    ]
    """<p>The configuration that controls generative capabilities such as summarization and figure captioning. Replaces the stored generative configuration, so a capability that you omit is turned off.</p>"""
    custom_configuration: NotRequired[
        "capo_textract.types.custom_configuration.CustomConfiguration"
    ]
    """<p>The configuration that associates blueprints with the project for custom output extraction. Replaces the stored custom configuration. To disable custom configuration, specify an empty <code>Blueprints</code> list.</p>"""
    splitter_configuration: NotRequired[
        "capo_textract.types.splitter_configuration.SplitterConfiguration"
    ]
    """<p>The configuration that controls whether multi-document packets are split into individual documents. Replaces the stored splitter configuration.</p>"""
    sensitive_data_configuration: NotRequired[
        "capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration"
    ]
    """<p>The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII). Replaces the stored sensitive data configuration. To turn off detection, set <code>DetectionMode</code> to <code>DISABLED</code>.</p>"""
    encryption_configuration: NotRequired[
        "capo_textract.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The AWS KMS encryption configuration used to encrypt the project at rest.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateProjectRequest) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
    if "extraction_configuration" in value:
        import capo_textract.types.extraction_configuration

        out["ExtractionConfiguration"] = (
            capo_textract.types.extraction_configuration._serialize_aws_json_1_1(
                value["extraction_configuration"]
            )
        )
    if "generative_configuration" in value:
        import capo_textract.types.generative_configuration

        out["GenerativeConfiguration"] = (
            capo_textract.types.generative_configuration._serialize_aws_json_1_1(
                value["generative_configuration"]
            )
        )
    if "custom_configuration" in value:
        import capo_textract.types.custom_configuration

        out["CustomConfiguration"] = (
            capo_textract.types.custom_configuration._serialize_aws_json_1_1(
                value["custom_configuration"]
            )
        )
    if "splitter_configuration" in value:
        import capo_textract.types.splitter_configuration

        out["SplitterConfiguration"] = (
            capo_textract.types.splitter_configuration._serialize_aws_json_1_1(
                value["splitter_configuration"]
            )
        )
    if "sensitive_data_configuration" in value:
        import capo_textract.types.sensitive_data_configuration

        out["SensitiveDataConfiguration"] = (
            capo_textract.types.sensitive_data_configuration._serialize_aws_json_1_1(
                value["sensitive_data_configuration"]
            )
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration._serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProjectRequest) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
    if "extraction_configuration" in value:
        import capo_textract.types.extraction_configuration

        out["ExtractionConfiguration"] = (
            capo_textract.types.extraction_configuration._serialize_cbor(
                value["extraction_configuration"]
            )
        )
    if "generative_configuration" in value:
        import capo_textract.types.generative_configuration

        out["GenerativeConfiguration"] = (
            capo_textract.types.generative_configuration._serialize_cbor(
                value["generative_configuration"]
            )
        )
    if "custom_configuration" in value:
        import capo_textract.types.custom_configuration

        out["CustomConfiguration"] = (
            capo_textract.types.custom_configuration._serialize_cbor(
                value["custom_configuration"]
            )
        )
    if "splitter_configuration" in value:
        import capo_textract.types.splitter_configuration

        out["SplitterConfiguration"] = (
            capo_textract.types.splitter_configuration._serialize_cbor(
                value["splitter_configuration"]
            )
        )
    if "sensitive_data_configuration" in value:
        import capo_textract.types.sensitive_data_configuration

        out["SensitiveDataConfiguration"] = (
            capo_textract.types.sensitive_data_configuration._serialize_cbor(
                value["sensitive_data_configuration"]
            )
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration._serialize_cbor(
                value["encryption_configuration"]
            )
        )
    return out
