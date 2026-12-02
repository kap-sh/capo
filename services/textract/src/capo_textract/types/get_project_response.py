"""Generated from Smithy shape ``com.amazonaws.textract#GetProjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.custom_configuration
    import capo_textract.types.date_time
    import capo_textract.types.encryption_configuration
    import capo_textract.types.extraction_configuration
    import capo_textract.types.generative_configuration
    import capo_textract.types.project_arn
    import capo_textract.types.project_description
    import capo_textract.types.project_name
    import capo_textract.types.project_status
    import capo_textract.types.sensitive_data_configuration
    import capo_textract.types.splitter_configuration


class GetProjectResponse(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    project_name: "capo_textract.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    project_description: NotRequired[
        "capo_textract.types.project_description.ProjectDescription"
    ]
    """<p>The description of the project.</p>"""
    status: "capo_textract.types.project_status.ProjectStatus"
    """<p>The status of the project, indicating whether it was created successfully or failed.</p>"""
    extraction_configuration: NotRequired[
        "capo_textract.types.extraction_configuration.ExtractionConfiguration"
    ]
    """<p>The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format.</p>"""
    generative_configuration: NotRequired[
        "capo_textract.types.generative_configuration.GenerativeConfiguration"
    ]
    """<p>The configuration that controls generative capabilities such as summarization and figure captioning.</p>"""
    custom_configuration: NotRequired[
        "capo_textract.types.custom_configuration.CustomConfiguration"
    ]
    """<p>The configuration that associates blueprints with the project for custom output extraction.</p>"""
    splitter_configuration: NotRequired[
        "capo_textract.types.splitter_configuration.SplitterConfiguration"
    ]
    """<p>The configuration that controls whether multi-document packets are split into individual documents.</p>"""
    sensitive_data_configuration: NotRequired[
        "capo_textract.types.sensitive_data_configuration.SensitiveDataConfiguration"
    ]
    """<p>The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII).</p>"""
    encryption_configuration: NotRequired[
        "capo_textract.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The AWS KMS encryption configuration used to encrypt the project at rest.</p>"""
    creation_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the project was created.</p>"""
    last_modified_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the project was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetProjectResponse) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    out["ProjectName"] = value["project_name"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
    import capo_textract.types.project_status

    out["Status"] = capo_textract.types.project_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "extraction_configuration" in value:
        import capo_textract.types.extraction_configuration

        out["ExtractionConfiguration"] = (
            capo_textract.types.extraction_configuration.serialize_aws_json_1_1(
                value["extraction_configuration"]
            )
        )
    if "generative_configuration" in value:
        import capo_textract.types.generative_configuration

        out["GenerativeConfiguration"] = (
            capo_textract.types.generative_configuration.serialize_aws_json_1_1(
                value["generative_configuration"]
            )
        )
    if "custom_configuration" in value:
        import capo_textract.types.custom_configuration

        out["CustomConfiguration"] = (
            capo_textract.types.custom_configuration.serialize_aws_json_1_1(
                value["custom_configuration"]
            )
        )
    if "splitter_configuration" in value:
        import capo_textract.types.splitter_configuration

        out["SplitterConfiguration"] = (
            capo_textract.types.splitter_configuration.serialize_aws_json_1_1(
                value["splitter_configuration"]
            )
        )
    if "sensitive_data_configuration" in value:
        import capo_textract.types.sensitive_data_configuration

        out["SensitiveDataConfiguration"] = (
            capo_textract.types.sensitive_data_configuration.serialize_aws_json_1_1(
                value["sensitive_data_configuration"]
            )
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    import capo_textract.types.date_time

    out["CreationTime"] = capo_textract.types.date_time.serialize_aws_json_1_1(
        value["creation_time"]
    )
    import capo_textract.types.date_time

    out["LastModifiedTime"] = capo_textract.types.date_time.serialize_aws_json_1_1(
        value["last_modified_time"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetProjectResponse:
    out: GetProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    else:
        out["project_name"] = ""
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("Status") is not None:
        import capo_textract.types.project_status

        out["status"] = capo_textract.types.project_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_textract.types.project_status.ProjectStatus", ""
        )
    if data.get("ExtractionConfiguration") is not None:
        import capo_textract.types.extraction_configuration

        out["extraction_configuration"] = (
            capo_textract.types.extraction_configuration.deserialize_aws_json_1_1(
                data["ExtractionConfiguration"]
            )
        )
    if data.get("GenerativeConfiguration") is not None:
        import capo_textract.types.generative_configuration

        out["generative_configuration"] = (
            capo_textract.types.generative_configuration.deserialize_aws_json_1_1(
                data["GenerativeConfiguration"]
            )
        )
    if data.get("CustomConfiguration") is not None:
        import capo_textract.types.custom_configuration

        out["custom_configuration"] = (
            capo_textract.types.custom_configuration.deserialize_aws_json_1_1(
                data["CustomConfiguration"]
            )
        )
    if data.get("SplitterConfiguration") is not None:
        import capo_textract.types.splitter_configuration

        out["splitter_configuration"] = (
            capo_textract.types.splitter_configuration.deserialize_aws_json_1_1(
                data["SplitterConfiguration"]
            )
        )
    if data.get("SensitiveDataConfiguration") is not None:
        import capo_textract.types.sensitive_data_configuration

        out["sensitive_data_configuration"] = (
            capo_textract.types.sensitive_data_configuration.deserialize_aws_json_1_1(
                data["SensitiveDataConfiguration"]
            )
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time.deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedTime") is not None:
        import capo_textract.types.date_time

        out["last_modified_time"] = (
            capo_textract.types.date_time.deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    else:
        import datetime

        out["last_modified_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetProjectResponse) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    out["ProjectName"] = value["project_name"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
    import capo_textract.types.project_status

    out["Status"] = capo_textract.types.project_status.serialize_cbor(value["status"])
    if "extraction_configuration" in value:
        import capo_textract.types.extraction_configuration

        out["ExtractionConfiguration"] = (
            capo_textract.types.extraction_configuration.serialize_cbor(
                value["extraction_configuration"]
            )
        )
    if "generative_configuration" in value:
        import capo_textract.types.generative_configuration

        out["GenerativeConfiguration"] = (
            capo_textract.types.generative_configuration.serialize_cbor(
                value["generative_configuration"]
            )
        )
    if "custom_configuration" in value:
        import capo_textract.types.custom_configuration

        out["CustomConfiguration"] = (
            capo_textract.types.custom_configuration.serialize_cbor(
                value["custom_configuration"]
            )
        )
    if "splitter_configuration" in value:
        import capo_textract.types.splitter_configuration

        out["SplitterConfiguration"] = (
            capo_textract.types.splitter_configuration.serialize_cbor(
                value["splitter_configuration"]
            )
        )
    if "sensitive_data_configuration" in value:
        import capo_textract.types.sensitive_data_configuration

        out["SensitiveDataConfiguration"] = (
            capo_textract.types.sensitive_data_configuration.serialize_cbor(
                value["sensitive_data_configuration"]
            )
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_cbor(
                value["encryption_configuration"]
            )
        )
    import capo_textract.types.date_time

    out["CreationTime"] = capo_textract.types.date_time.serialize_cbor(
        value["creation_time"]
    )
    import capo_textract.types.date_time

    out["LastModifiedTime"] = capo_textract.types.date_time.serialize_cbor(
        value["last_modified_time"]
    )
    return out


def deserialize_cbor(data: dict) -> GetProjectResponse:
    out: GetProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    else:
        out["project_name"] = ""
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("Status") is not None:
        import capo_textract.types.project_status

        out["status"] = capo_textract.types.project_status.deserialize_cbor(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_textract.types.project_status.ProjectStatus", ""
        )
    if data.get("ExtractionConfiguration") is not None:
        import capo_textract.types.extraction_configuration

        out["extraction_configuration"] = (
            capo_textract.types.extraction_configuration.deserialize_cbor(
                data["ExtractionConfiguration"]
            )
        )
    if data.get("GenerativeConfiguration") is not None:
        import capo_textract.types.generative_configuration

        out["generative_configuration"] = (
            capo_textract.types.generative_configuration.deserialize_cbor(
                data["GenerativeConfiguration"]
            )
        )
    if data.get("CustomConfiguration") is not None:
        import capo_textract.types.custom_configuration

        out["custom_configuration"] = (
            capo_textract.types.custom_configuration.deserialize_cbor(
                data["CustomConfiguration"]
            )
        )
    if data.get("SplitterConfiguration") is not None:
        import capo_textract.types.splitter_configuration

        out["splitter_configuration"] = (
            capo_textract.types.splitter_configuration.deserialize_cbor(
                data["SplitterConfiguration"]
            )
        )
    if data.get("SensitiveDataConfiguration") is not None:
        import capo_textract.types.sensitive_data_configuration

        out["sensitive_data_configuration"] = (
            capo_textract.types.sensitive_data_configuration.deserialize_cbor(
                data["SensitiveDataConfiguration"]
            )
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_cbor(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time.deserialize_cbor(
            data["CreationTime"]
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedTime") is not None:
        import capo_textract.types.date_time

        out["last_modified_time"] = capo_textract.types.date_time.deserialize_cbor(
            data["LastModifiedTime"]
        )
    else:
        import datetime

        out["last_modified_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
