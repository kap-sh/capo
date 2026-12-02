"""Generated from Smithy shape ``com.amazonaws.textract#UpdateBlueprintRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_schema
    import capo_textract.types.encryption_configuration


class UpdateBlueprintRequest(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint to update.</p>"""
    schema: NotRequired["capo_textract.types.blueprint_schema.BlueprintSchema"]
    """<p>The updated schema of the blueprint, which defines the fields to extract and their expected structure.</p>"""
    encryption_configuration: NotRequired[
        "capo_textract.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The AWS KMS encryption configuration used to encrypt the blueprint at rest.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateBlueprintRequest) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "schema" in value:
        out["Schema"] = value["schema"]
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateBlueprintRequest:
    out: UpdateBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateBlueprintRequest) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "schema" in value:
        out["Schema"] = value["schema"]
    if "encryption_configuration" in value:
        import capo_textract.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_textract.types.encryption_configuration.serialize_cbor(
                value["encryption_configuration"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> UpdateBlueprintRequest:
    out: UpdateBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_textract.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_textract.types.encryption_configuration.deserialize_cbor(
                data["EncryptionConfiguration"]
            )
        )
    return out
