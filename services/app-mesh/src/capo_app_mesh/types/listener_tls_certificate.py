"""Generated from Smithy shape ``com.amazonaws.appmesh#ListenerTlsCertificate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError, SerializationError
from capo_app_mesh.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_app_mesh.types.listener_tls_acm_certificate
    import capo_app_mesh.types.listener_tls_file_certificate
    import capo_app_mesh.types.listener_tls_sds_certificate


class ListenerTlsCertificateAcmMember(TypedDict, closed=True):
    acm: "capo_app_mesh.types.listener_tls_acm_certificate.ListenerTlsAcmCertificate"


class ListenerTlsCertificateFileMember(TypedDict, closed=True):
    file: "capo_app_mesh.types.listener_tls_file_certificate.ListenerTlsFileCertificate"


class ListenerTlsCertificateSdsMember(TypedDict, closed=True):
    sds: "capo_app_mesh.types.listener_tls_sds_certificate.ListenerTlsSdsCertificate"


ListenerTlsCertificate: TypeAlias = (
    ListenerTlsCertificateAcmMember
    | ListenerTlsCertificateFileMember
    | ListenerTlsCertificateSdsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ListenerTlsCertificate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListenerTlsCertificate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "acm" in value:
        import capo_app_mesh.types.listener_tls_acm_certificate

        return {
            "acm": capo_app_mesh.types.listener_tls_acm_certificate._serialize_json(
                value["acm"]
            )
        }
    elif "file" in value:
        import capo_app_mesh.types.listener_tls_file_certificate

        return {
            "file": capo_app_mesh.types.listener_tls_file_certificate._serialize_json(
                value["file"]
            )
        }
    elif "sds" in value:
        import capo_app_mesh.types.listener_tls_sds_certificate

        return {
            "sds": capo_app_mesh.types.listener_tls_sds_certificate._serialize_json(
                value["sds"]
            )
        }
    else:
        raise SerializationError("ListenerTlsCertificate: no variant present")


def _deserialize_json(data: dict) -> ListenerTlsCertificate:
    if data.get("acm") is not None:
        import capo_app_mesh.types.listener_tls_acm_certificate

        return {
            "acm": capo_app_mesh.types.listener_tls_acm_certificate._deserialize_json(
                data["acm"]
            )
        }
    elif data.get("file") is not None:
        import capo_app_mesh.types.listener_tls_file_certificate

        return {
            "file": capo_app_mesh.types.listener_tls_file_certificate._deserialize_json(
                data["file"]
            )
        }
    elif data.get("sds") is not None:
        import capo_app_mesh.types.listener_tls_sds_certificate

        return {
            "sds": capo_app_mesh.types.listener_tls_sds_certificate._deserialize_json(
                data["sds"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ListenerTlsCertificate: no recognized variant key")
