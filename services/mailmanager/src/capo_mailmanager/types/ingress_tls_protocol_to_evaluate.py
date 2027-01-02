"""Generated from Smithy shape ``com.amazonaws.mailmanager#IngressTlsProtocolToEvaluate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.ingress_tls_attribute


class IngressTlsProtocolToEvaluateAttributeMember(TypedDict, closed=True):
    Attribute: "capo_mailmanager.types.ingress_tls_attribute.IngressTlsAttribute"


IngressTlsProtocolToEvaluate: TypeAlias = (
    IngressTlsProtocolToEvaluateAttributeMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngressTlsProtocolToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IngressTlsProtocolToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.ingress_tls_attribute

        return {
            "Attribute": capo_mailmanager.types.ingress_tls_attribute._serialize_aws_json_1_0(
                value["Attribute"]
            )
        }
    else:
        raise SerializationError("IngressTlsProtocolToEvaluate: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> IngressTlsProtocolToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.ingress_tls_attribute

        return {
            "Attribute": capo_mailmanager.types.ingress_tls_attribute._deserialize_aws_json_1_0(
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
            "IngressTlsProtocolToEvaluate: no recognized variant key"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IngressTlsProtocolToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IngressTlsProtocolToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.ingress_tls_attribute

        return {
            "Attribute": capo_mailmanager.types.ingress_tls_attribute._serialize_cbor(
                value["Attribute"]
            )
        }
    else:
        raise SerializationError("IngressTlsProtocolToEvaluate: no variant present")


def _deserialize_cbor(data: dict) -> IngressTlsProtocolToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.ingress_tls_attribute

        return {
            "Attribute": capo_mailmanager.types.ingress_tls_attribute._deserialize_cbor(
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
            "IngressTlsProtocolToEvaluate: no recognized variant key"
        )
