"""Generated from Smithy shape ``com.amazonaws.textract#BlueprintSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_arn
    import capo_textract.types.blueprint_name
    import capo_textract.types.blueprint_version
    import capo_textract.types.date_time
    import capo_textract.types.resource_owner


class BlueprintSummary(TypedDict, closed=True):
    blueprint_arn: "capo_textract.types.blueprint_arn.BlueprintArn"
    """<p>The Amazon Resource Name (ARN) of the blueprint.</p>"""
    blueprint_name: NotRequired["capo_textract.types.blueprint_name.BlueprintName"]
    """<p>The name of the blueprint.</p>"""
    blueprint_version: NotRequired[
        "capo_textract.types.blueprint_version.BlueprintVersion"
    ]
    """<p>The version of the blueprint.</p>"""
    resource_owner: NotRequired["capo_textract.types.resource_owner.ResourceOwner"]
    """<p>Whether the blueprint is owned by your account or provided by Amazon Textract.</p>"""
    creation_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the blueprint was created.</p>"""
    last_modified_time: NotRequired["capo_textract.types.date_time.DateTime"]
    """<p>The date and time that the blueprint was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BlueprintSummary) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_name" in value:
        out["BlueprintName"] = value["blueprint_name"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    if "resource_owner" in value:
        import capo_textract.types.resource_owner

        out["ResourceOwner"] = (
            capo_textract.types.resource_owner.serialize_aws_json_1_1(
                value["resource_owner"]
            )
        )
    import capo_textract.types.date_time

    out["CreationTime"] = capo_textract.types.date_time.serialize_aws_json_1_1(
        value["creation_time"]
    )
    if "last_modified_time" in value:
        import capo_textract.types.date_time

        out["LastModifiedTime"] = capo_textract.types.date_time.serialize_aws_json_1_1(
            value["last_modified_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> BlueprintSummary:
    out: BlueprintSummary = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    if data.get("ResourceOwner") is not None:
        import capo_textract.types.resource_owner

        out["resource_owner"] = (
            capo_textract.types.resource_owner.deserialize_aws_json_1_1(
                data["ResourceOwner"]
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
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BlueprintSummary) -> dict:
    out: dict = {}
    out["BlueprintArn"] = value["blueprint_arn"]
    if "blueprint_name" in value:
        out["BlueprintName"] = value["blueprint_name"]
    if "blueprint_version" in value:
        out["BlueprintVersion"] = value["blueprint_version"]
    if "resource_owner" in value:
        import capo_textract.types.resource_owner

        out["ResourceOwner"] = capo_textract.types.resource_owner.serialize_cbor(
            value["resource_owner"]
        )
    import capo_textract.types.date_time

    out["CreationTime"] = capo_textract.types.date_time.serialize_cbor(
        value["creation_time"]
    )
    if "last_modified_time" in value:
        import capo_textract.types.date_time

        out["LastModifiedTime"] = capo_textract.types.date_time.serialize_cbor(
            value["last_modified_time"]
        )
    return out


def deserialize_cbor(data: dict) -> BlueprintSummary:
    out: BlueprintSummary = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintArn") is not None:
        out["blueprint_arn"] = data["BlueprintArn"]
    else:
        out["blueprint_arn"] = ""
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    if data.get("BlueprintVersion") is not None:
        out["blueprint_version"] = data["BlueprintVersion"]
    if data.get("ResourceOwner") is not None:
        import capo_textract.types.resource_owner

        out["resource_owner"] = capo_textract.types.resource_owner.deserialize_cbor(
            data["ResourceOwner"]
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
    return out
