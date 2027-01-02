"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualGatewayTlsValidationContextTrust``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError, SerializationError
from capo_app_mesh.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust
    import capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust
    import capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust


class VirtualGatewayTlsValidationContextTrustAcmMember(TypedDict, closed=True):
    acm: "capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust.VirtualGatewayTlsValidationContextAcmTrust"


class VirtualGatewayTlsValidationContextTrustFileMember(TypedDict, closed=True):
    file: "capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust.VirtualGatewayTlsValidationContextFileTrust"


class VirtualGatewayTlsValidationContextTrustSdsMember(TypedDict, closed=True):
    sds: "capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust.VirtualGatewayTlsValidationContextSdsTrust"


VirtualGatewayTlsValidationContextTrust: TypeAlias = (
    VirtualGatewayTlsValidationContextTrustAcmMember
    | VirtualGatewayTlsValidationContextTrustFileMember
    | VirtualGatewayTlsValidationContextTrustSdsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualGatewayTlsValidationContextTrust) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"VirtualGatewayTlsValidationContextTrust: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "acm" in value:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust

        return {
            "acm": capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust._serialize_json(
                value["acm"]
            )
        }
    elif "file" in value:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust

        return {
            "file": capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust._serialize_json(
                value["file"]
            )
        }
    elif "sds" in value:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust

        return {
            "sds": capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust._serialize_json(
                value["sds"]
            )
        }
    else:
        raise SerializationError(
            "VirtualGatewayTlsValidationContextTrust: no variant present"
        )


def _deserialize_json(data: dict) -> VirtualGatewayTlsValidationContextTrust:
    if data.get("acm") is not None:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust

        return {
            "acm": capo_app_mesh.types.virtual_gateway_tls_validation_context_acm_trust._deserialize_json(
                data["acm"]
            )
        }
    elif data.get("file") is not None:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust

        return {
            "file": capo_app_mesh.types.virtual_gateway_tls_validation_context_file_trust._deserialize_json(
                data["file"]
            )
        }
    elif data.get("sds") is not None:
        import capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust

        return {
            "sds": capo_app_mesh.types.virtual_gateway_tls_validation_context_sds_trust._deserialize_json(
                data["sds"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "VirtualGatewayTlsValidationContextTrust: no recognized variant key"
        )
