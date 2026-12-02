"""Generated from Smithy shape ``com.amazonaws.textract#GetBlueprintResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_name
    import capo_textract.types.blueprint_schema
    import capo_textract.types.blueprint_version
    import capo_textract.types.date_time
    import capo_textract.types.kms_encryption_context
    import capo_textract.types.kms_key_id


class GetBlueprintResponse(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint.</p>"""
    blueprint_name: "capo_textract.types.blueprint_name.BlueprintName"
    """<p>The name of the blueprint.</p>"""
    blueprint_version: NotRequired[
        "capo_textract.types.blueprint_version.BlueprintVersion"
    ]
    """<p>The version of the blueprint.</p>"""
    schema: "capo_textract.types.blueprint_schema.BlueprintSchema"
    """<p>The schema of the blueprint, which defines the fields to extract and their expected structure.</p>"""
    kms_key_id: NotRequired["capo_textract.types.kms_key_id.KMSKeyId"]
    """<p>The identifier of the AWS KMS key used to encrypt the blueprint.</p>"""
    kms_encryption_context: NotRequired[
        "capo_textract.types.kms_encryption_context.KmsEncryptionContext"
    ]
    """<p>The AWS KMS encryption context used when encrypting the blueprint.</p>"""
    creation_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the blueprint was created.</p>"""
    last_modified_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the blueprint was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetBlueprintResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    out["BlueprintName"] = value["blueprint_name"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    out["Schema"] = value["schema"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "kms_encryption_context" in value:
        import capo_textract.types.kms_encryption_context

        out["KmsEncryptionContext"] = (
            capo_textract.types.kms_encryption_context.serialize_aws_json_1_1(
                value["kms_encryption_context"]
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


def deserialize_aws_json_1_1(data: dict) -> GetBlueprintResponse:
    out: GetBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    else:
        out["blueprint_name"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    else:
        out["schema"] = ""
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("KmsEncryptionContext") is not None:
        import capo_textract.types.kms_encryption_context

        out["kms_encryption_context"] = (
            capo_textract.types.kms_encryption_context.deserialize_aws_json_1_1(
                data["KmsEncryptionContext"]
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
def serialize_cbor(value: GetBlueprintResponse) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    out["BlueprintName"] = value["blueprint_name"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    out["Schema"] = value["schema"]
    if "kms_key_id" in value:
        out["KmsKeyId"] = value["kms_key_id"]
    if "kms_encryption_context" in value:
        import capo_textract.types.kms_encryption_context

        out["KmsEncryptionContext"] = (
            capo_textract.types.kms_encryption_context.serialize_cbor(
                value["kms_encryption_context"]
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


def deserialize_cbor(data: dict) -> GetBlueprintResponse:
    out: GetBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    else:
        out["blueprint_name"] = ""
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    else:
        out["schema"] = ""
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("KmsEncryptionContext") is not None:
        import capo_textract.types.kms_encryption_context

        out["kms_encryption_context"] = (
            capo_textract.types.kms_encryption_context.deserialize_cbor(
                data["KmsEncryptionContext"]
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
