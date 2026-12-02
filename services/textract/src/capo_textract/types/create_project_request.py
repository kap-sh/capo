"""Generated from Smithy shape ``com.amazonaws.textract#CreateProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_textract.errors import DeserializationError

if TYPE_CHECKING:
    import capo_textract.types.client_request_token
    import capo_textract.types.custom_configuration
    import capo_textract.types.encryption_configuration
    import capo_textract.types.extraction_configuration
    import capo_textract.types.generative_configuration
    import capo_textract.types.project_description
    import capo_textract.types.project_name
    import capo_textract.types.sensitive_data_configuration
    import capo_textract.types.splitter_configuration
    import capo_textract.types.tag_map


class CreateProjectRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_textract.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error.</p>"""
    project_name: "capo_textract.types.project_name.ProjectName"
    """<p>A unique name for the project.</p>"""
    project_description: NotRequired[
        "capo_textract.types.project_description.ProjectDescription"
    ]
    """<p>A description of the project.</p>"""
    extraction_configuration: (
        "capo_textract.types.extraction_configuration.ExtractionConfiguration"
    )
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
    """<p>The AWS KMS encryption configuration used to encrypt the project at rest. If you don't specify a value, Amazon Textract encrypts the project using an AWS owned key.</p>"""
    tags: NotRequired["capo_textract.types.tag_map.TagMap"]
    """<p>A set of tags (key-value pairs) to assign to the project.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateProjectRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    out["ProjectName"] = value["project_name"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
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
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateProjectRequest:
    out: CreateProjectRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    else:
        out["project_name"] = ""
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("ExtractionConfiguration") is not None:
        import capo_textract.types.extraction_configuration

        out["extraction_configuration"] = (
            capo_textract.types.extraction_configuration.deserialize_aws_json_1_1(
                data["ExtractionConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateProjectRequest.extraction_configuration required"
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
    if data.get("Tags") is not None:
        import capo_textract.types.tag_map

        out["tags"] = capo_textract.types.tag_map.deserialize_aws_json_1_1(data["Tags"])
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProjectRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    out["ProjectName"] = value["project_name"]
    if "project_description" in value:
        out["ProjectDescription"] = value["project_description"]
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
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateProjectRequest:
    out: CreateProjectRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    else:
        out["project_name"] = ""
    if data.get("ProjectDescription") is not None:
        out["project_description"] = data["ProjectDescription"]
    if data.get("ExtractionConfiguration") is not None:
        import capo_textract.types.extraction_configuration

        out["extraction_configuration"] = (
            capo_textract.types.extraction_configuration.deserialize_cbor(
                data["ExtractionConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateProjectRequest.extraction_configuration required"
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
    if data.get("Tags") is not None:
        import capo_textract.types.tag_map

        out["tags"] = capo_textract.types.tag_map.deserialize_cbor(data["Tags"])
    return out
