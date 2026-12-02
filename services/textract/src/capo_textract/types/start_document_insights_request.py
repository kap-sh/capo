"""Generated from Smithy shape ``com.amazonaws.textract#StartDocumentInsightsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_textract.errors import DeserializationError

if TYPE_CHECKING:
    import capo_textract.types.blueprint_items
    import capo_textract.types.encryption_configuration
    import capo_textract.types.input_configuration
    import capo_textract.types.notification_configuration
    import capo_textract.types.output_configuration
    import capo_textract.types.project_arn
    import capo_textract.types.tag_map


class StartDocumentInsightsRequest(TypedDict, closed=True):
    input_configuration: "capo_textract.types.input_configuration.InputConfiguration"
    """<p>The Amazon S3 location of the input document to analyze.</p>"""
    output_configuration: "capo_textract.types.output_configuration.OutputConfiguration"
    """<p>The Amazon S3 location where the analysis results are written.</p>"""
    project_arn: NotRequired["capo_textract.types.project_arn.ProjectArn"]
    """<p>The Amazon Resource Name (ARN) of the project whose configuration is used to analyze the document.</p>"""
    blueprints: NotRequired["capo_textract.types.blueprint_items.BlueprintItems"]
    """<p>The blueprints used to extract custom structured output from the document.</p>"""
    encryption_configuration: NotRequired[
        "capo_textract.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The AWS KMS encryption configuration used to encrypt the analysis output. If you don't specify a value, Amazon Textract encrypts the output using an AWS owned key.</p>"""
    notification_configuration: NotRequired[
        "capo_textract.types.notification_configuration.NotificationConfiguration"
    ]
    """<p>Notification settings for the job.</p>"""
    tags: NotRequired["capo_textract.types.tag_map.TagMap"]
    """<p>A set of tags (key-value pairs) to assign to the document insights job.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StartDocumentInsightsRequest) -> dict:
    out: dict = {}
    import capo_textract.types.input_configuration

    out["InputConfiguration"] = (
        capo_textract.types.input_configuration.serialize_aws_json_1_1(
            value["input_configuration"]
        )
    )
    import capo_textract.types.output_configuration

    out["OutputConfiguration"] = (
        capo_textract.types.output_configuration.serialize_aws_json_1_1(
            value["output_configuration"]
        )
    )
    if "project_arn" in value:
        out["ProjectArn"] = value["project_arn"]
    if "blueprints" in value:
        import capo_textract.types.blueprint_items

        out["Blueprints"] = capo_textract.types.blueprint_items.serialize_aws_json_1_1(
            value["blueprints"]
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    if "notification_configuration" in value:
        import capo_textract.types.notification_configuration

        out["NotificationConfiguration"] = (
            capo_textract.types.notification_configuration.serialize_aws_json_1_1(
                value["notification_configuration"]
            )
        )
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> StartDocumentInsightsRequest:
    out: StartDocumentInsightsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InputConfiguration") is not None:
        import capo_textract.types.input_configuration

        out["input_configuration"] = (
            capo_textract.types.input_configuration.deserialize_aws_json_1_1(
                data["InputConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "StartDocumentInsightsRequest.input_configuration required"
        )
    if data.get("OutputConfiguration") is not None:
        import capo_textract.types.output_configuration

        out["output_configuration"] = (
            capo_textract.types.output_configuration.deserialize_aws_json_1_1(
                data["OutputConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "StartDocumentInsightsRequest.output_configuration required"
        )
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_items

        out["blueprints"] = (
            capo_textract.types.blueprint_items.deserialize_aws_json_1_1(
                data["Blueprints"]
            )
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("NotificationConfiguration") is not None:
        import capo_textract.types.notification_configuration

        out["notification_configuration"] = (
            capo_textract.types.notification_configuration.deserialize_aws_json_1_1(
                data["NotificationConfiguration"]
            )
        )
    if data.get("Tags") is not None:
        import capo_textract.types.tag_map

        out["tags"] = capo_textract.types.tag_map.deserialize_aws_json_1_1(data["Tags"])
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartDocumentInsightsRequest) -> dict:
    out: dict = {}
    import capo_textract.types.input_configuration

    out["InputConfiguration"] = capo_textract.types.input_configuration.serialize_cbor(
        value["input_configuration"]
    )
    import capo_textract.types.output_configuration

    out["OutputConfiguration"] = (
        capo_textract.types.output_configuration.serialize_cbor(
            value["output_configuration"]
        )
    )
    if "project_arn" in value:
        out["ProjectArn"] = value["project_arn"]
    if "blueprints" in value:
        import capo_textract.types.blueprint_items

        out["Blueprints"] = capo_textract.types.blueprint_items.serialize_cbor(
            value["blueprints"]
        )
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_cbor(
                value["encryption_configuration"]
            )
        )
    if "notification_configuration" in value:
        import capo_textract.types.notification_configuration

        out["NotificationConfiguration"] = (
            capo_textract.types.notification_configuration.serialize_cbor(
                value["notification_configuration"]
            )
        )
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> StartDocumentInsightsRequest:
    out: StartDocumentInsightsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InputConfiguration") is not None:
        import capo_textract.types.input_configuration

        out["input_configuration"] = (
            capo_textract.types.input_configuration.deserialize_cbor(
                data["InputConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "StartDocumentInsightsRequest.input_configuration required"
        )
    if data.get("OutputConfiguration") is not None:
        import capo_textract.types.output_configuration

        out["output_configuration"] = (
            capo_textract.types.output_configuration.deserialize_cbor(
                data["OutputConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "StartDocumentInsightsRequest.output_configuration required"
        )
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_items

        out["blueprints"] = capo_textract.types.blueprint_items.deserialize_cbor(
            data["Blueprints"]
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_cbor(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("NotificationConfiguration") is not None:
        import capo_textract.types.notification_configuration

        out["notification_configuration"] = (
            capo_textract.types.notification_configuration.deserialize_cbor(
                data["NotificationConfiguration"]
            )
        )
    if data.get("Tags") is not None:
        import capo_textract.types.tag_map

        out["tags"] = capo_textract.types.tag_map.deserialize_cbor(data["Tags"])
    return out
