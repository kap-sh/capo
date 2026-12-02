"""Generated from Smithy shape ``com.amazonaws.textract#CreateBlueprintRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_name
    import capo_textract.types.blueprint_schema
    import capo_textract.types.client_request_token
    import capo_textract.types.encryption_configuration
    import capo_textract.types.tag_map


class CreateBlueprintRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_textract.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error.</p>"""
    blueprint_name: "capo_textract.types.blueprint_name.BlueprintName"
    """<p>A unique name for the blueprint.</p>"""
    schema: "capo_textract.types.blueprint_schema.BlueprintSchema"
    """<p>The schema of the blueprint, which defines the fields to extract and their expected structure.</p>"""
    encryption_configuration: NotRequired[
        "capo_textract.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The AWS KMS encryption configuration used to encrypt the blueprint at rest.</p>"""
    tags: NotRequired["capo_textract.types.tag_map.TagMap"]
    """<p>A set of tags (key-value pairs) to assign to the blueprint.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateBlueprintRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    out["BlueprintName"] = value["blueprint_name"]
    out["Schema"] = value["schema"]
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


def deserialize_aws_json_1_1(data: dict) -> CreateBlueprintRequest:
    out: CreateBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    else:
        out["blueprint_name"] = ""
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    else:
        out["schema"] = ""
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
def serialize_cbor(value: CreateBlueprintRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    out["BlueprintName"] = value["blueprint_name"]
    out["Schema"] = value["schema"]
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


def deserialize_cbor(data: dict) -> CreateBlueprintRequest:
    out: CreateBlueprintRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    else:
        out["blueprint_name"] = ""
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    else:
        out["schema"] = ""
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
