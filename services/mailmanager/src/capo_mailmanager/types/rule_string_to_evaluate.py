"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleStringToEvaluate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.analysis
    import capo_mailmanager.types.mime_header_attribute
    import capo_mailmanager.types.rule_client_certificate_attribute
    import capo_mailmanager.types.rule_string_email_attribute


class RuleStringToEvaluateAttributeMember(TypedDict, closed=True):
    Attribute: (
        "capo_mailmanager.types.rule_string_email_attribute.RuleStringEmailAttribute"
    )


class RuleStringToEvaluateMimeHeaderAttributeMember(TypedDict, closed=True):
    MimeHeaderAttribute: (
        "capo_mailmanager.types.mime_header_attribute.MimeHeaderAttribute"
    )


class RuleStringToEvaluateAnalysisMember(TypedDict, closed=True):
    Analysis: "capo_mailmanager.types.analysis.Analysis"


class RuleStringToEvaluateClientCertificateAttributeMember(TypedDict, closed=True):
    ClientCertificateAttribute: "capo_mailmanager.types.rule_client_certificate_attribute.RuleClientCertificateAttribute"


RuleStringToEvaluate: TypeAlias = (
    RuleStringToEvaluateAttributeMember
    | RuleStringToEvaluateMimeHeaderAttributeMember
    | RuleStringToEvaluateAnalysisMember
    | RuleStringToEvaluateClientCertificateAttributeMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleStringToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleStringToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.rule_string_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_string_email_attribute._serialize_aws_json_1_0(
                value["Attribute"]
            )
        }
    elif "MimeHeaderAttribute" in value:
        return {"MimeHeaderAttribute": value["MimeHeaderAttribute"]}
    elif "Analysis" in value:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._serialize_aws_json_1_0(
                value["Analysis"]
            )
        }
    elif "ClientCertificateAttribute" in value:
        import capo_mailmanager.types.rule_client_certificate_attribute

        return {
            "ClientCertificateAttribute": capo_mailmanager.types.rule_client_certificate_attribute._serialize_aws_json_1_0(
                value["ClientCertificateAttribute"]
            )
        }
    else:
        raise SerializationError("RuleStringToEvaluate: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> RuleStringToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.rule_string_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_string_email_attribute._deserialize_aws_json_1_0(
                data["Attribute"]
            )
        }
    elif data.get("MimeHeaderAttribute") is not None:
        return {"MimeHeaderAttribute": data["MimeHeaderAttribute"]}
    elif data.get("Analysis") is not None:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._deserialize_aws_json_1_0(
                data["Analysis"]
            )
        }
    elif data.get("ClientCertificateAttribute") is not None:
        import capo_mailmanager.types.rule_client_certificate_attribute

        return {
            "ClientCertificateAttribute": capo_mailmanager.types.rule_client_certificate_attribute._deserialize_aws_json_1_0(
                data["ClientCertificateAttribute"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleStringToEvaluate: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleStringToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleStringToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.rule_string_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_string_email_attribute._serialize_cbor(
                value["Attribute"]
            )
        }
    elif "MimeHeaderAttribute" in value:
        return {"MimeHeaderAttribute": value["MimeHeaderAttribute"]}
    elif "Analysis" in value:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._serialize_cbor(
                value["Analysis"]
            )
        }
    elif "ClientCertificateAttribute" in value:
        import capo_mailmanager.types.rule_client_certificate_attribute

        return {
            "ClientCertificateAttribute": capo_mailmanager.types.rule_client_certificate_attribute._serialize_cbor(
                value["ClientCertificateAttribute"]
            )
        }
    else:
        raise SerializationError("RuleStringToEvaluate: no variant present")


def _deserialize_cbor(data: dict) -> RuleStringToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.rule_string_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_string_email_attribute._deserialize_cbor(
                data["Attribute"]
            )
        }
    elif data.get("MimeHeaderAttribute") is not None:
        return {"MimeHeaderAttribute": data["MimeHeaderAttribute"]}
    elif data.get("Analysis") is not None:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._deserialize_cbor(
                data["Analysis"]
            )
        }
    elif data.get("ClientCertificateAttribute") is not None:
        import capo_mailmanager.types.rule_client_certificate_attribute

        return {
            "ClientCertificateAttribute": capo_mailmanager.types.rule_client_certificate_attribute._deserialize_cbor(
                data["ClientCertificateAttribute"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleStringToEvaluate: no recognized variant key")
