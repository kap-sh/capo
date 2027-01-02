"""Generated from Smithy shape ``com.amazonaws.mailmanager#ArchiveBooleanToEvaluate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.archive_boolean_email_attribute


class ArchiveBooleanToEvaluateAttributeMember(TypedDict, closed=True):
    Attribute: "capo_mailmanager.types.archive_boolean_email_attribute.ArchiveBooleanEmailAttribute"


ArchiveBooleanToEvaluate: TypeAlias = (
    ArchiveBooleanToEvaluateAttributeMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ArchiveBooleanToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ArchiveBooleanToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.archive_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.archive_boolean_email_attribute._serialize_aws_json_1_0(
                value["Attribute"]
            )
        }
    else:
        raise SerializationError("ArchiveBooleanToEvaluate: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> ArchiveBooleanToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.archive_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.archive_boolean_email_attribute._deserialize_aws_json_1_0(
                data["Attribute"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ArchiveBooleanToEvaluate: no recognized variant key"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ArchiveBooleanToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ArchiveBooleanToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.archive_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.archive_boolean_email_attribute._serialize_cbor(
                value["Attribute"]
            )
        }
    else:
        raise SerializationError("ArchiveBooleanToEvaluate: no variant present")


def _deserialize_cbor(data: dict) -> ArchiveBooleanToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.archive_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.archive_boolean_email_attribute._deserialize_cbor(
                data["Attribute"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ArchiveBooleanToEvaluate: no recognized variant key"
        )
