"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#ImportKeyMaterial``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import SerializationError
from capo_payment_cryptography.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography.types.import_as2805_key_cryptogram
    import capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block
    import capo_payment_cryptography.types.import_key_cryptogram
    import capo_payment_cryptography.types.import_tr31_key_block
    import capo_payment_cryptography.types.import_tr34_key_block
    import capo_payment_cryptography.types.root_certificate_public_key
    import capo_payment_cryptography.types.trusted_certificate_public_key


class ImportKeyMaterialRootCertificatePublicKeyMember(TypedDict, closed=True):
    RootCertificatePublicKey: "capo_payment_cryptography.types.root_certificate_public_key.RootCertificatePublicKey"


class ImportKeyMaterialTrustedCertificatePublicKeyMember(TypedDict, closed=True):
    TrustedCertificatePublicKey: "capo_payment_cryptography.types.trusted_certificate_public_key.TrustedCertificatePublicKey"


class ImportKeyMaterialTr31KeyBlockMember(TypedDict, closed=True):
    Tr31KeyBlock: (
        "capo_payment_cryptography.types.import_tr31_key_block.ImportTr31KeyBlock"
    )


class ImportKeyMaterialTr34KeyBlockMember(TypedDict, closed=True):
    Tr34KeyBlock: (
        "capo_payment_cryptography.types.import_tr34_key_block.ImportTr34KeyBlock"
    )


class ImportKeyMaterialKeyCryptogramMember(TypedDict, closed=True):
    KeyCryptogram: (
        "capo_payment_cryptography.types.import_key_cryptogram.ImportKeyCryptogram"
    )


class ImportKeyMaterialDiffieHellmanTr31KeyBlockMember(TypedDict, closed=True):
    DiffieHellmanTr31KeyBlock: "capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block.ImportDiffieHellmanTr31KeyBlock"


class ImportKeyMaterialAs2805KeyCryptogramMember(TypedDict, closed=True):
    As2805KeyCryptogram: "capo_payment_cryptography.types.import_as2805_key_cryptogram.ImportAs2805KeyCryptogram"


ImportKeyMaterial: TypeAlias = (
    ImportKeyMaterialRootCertificatePublicKeyMember
    | ImportKeyMaterialTrustedCertificatePublicKeyMember
    | ImportKeyMaterialTr31KeyBlockMember
    | ImportKeyMaterialTr34KeyBlockMember
    | ImportKeyMaterialKeyCryptogramMember
    | ImportKeyMaterialDiffieHellmanTr31KeyBlockMember
    | ImportKeyMaterialAs2805KeyCryptogramMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ImportKeyMaterial) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ImportKeyMaterial: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "RootCertificatePublicKey" in value:
        import capo_payment_cryptography.types.root_certificate_public_key

        return {
            "RootCertificatePublicKey": capo_payment_cryptography.types.root_certificate_public_key._serialize_aws_json_1_0(
                value["RootCertificatePublicKey"]
            )
        }
    elif "TrustedCertificatePublicKey" in value:
        import capo_payment_cryptography.types.trusted_certificate_public_key

        return {
            "TrustedCertificatePublicKey": capo_payment_cryptography.types.trusted_certificate_public_key._serialize_aws_json_1_0(
                value["TrustedCertificatePublicKey"]
            )
        }
    elif "Tr31KeyBlock" in value:
        import capo_payment_cryptography.types.import_tr31_key_block

        return {
            "Tr31KeyBlock": capo_payment_cryptography.types.import_tr31_key_block._serialize_aws_json_1_0(
                value["Tr31KeyBlock"]
            )
        }
    elif "Tr34KeyBlock" in value:
        import capo_payment_cryptography.types.import_tr34_key_block

        return {
            "Tr34KeyBlock": capo_payment_cryptography.types.import_tr34_key_block._serialize_aws_json_1_0(
                value["Tr34KeyBlock"]
            )
        }
    elif "KeyCryptogram" in value:
        import capo_payment_cryptography.types.import_key_cryptogram

        return {
            "KeyCryptogram": capo_payment_cryptography.types.import_key_cryptogram._serialize_aws_json_1_0(
                value["KeyCryptogram"]
            )
        }
    elif "DiffieHellmanTr31KeyBlock" in value:
        import capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block

        return {
            "DiffieHellmanTr31KeyBlock": capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block._serialize_aws_json_1_0(
                value["DiffieHellmanTr31KeyBlock"]
            )
        }
    elif "As2805KeyCryptogram" in value:
        import capo_payment_cryptography.types.import_as2805_key_cryptogram

        return {
            "As2805KeyCryptogram": capo_payment_cryptography.types.import_as2805_key_cryptogram._serialize_aws_json_1_0(
                value["As2805KeyCryptogram"]
            )
        }
    else:
        raise SerializationError("ImportKeyMaterial: no variant present")


def _redact_sensitive(value: ImportKeyMaterial) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Tr31KeyBlock" in value:
        import capo_payment_cryptography.types.import_tr31_key_block

        out["Tr31KeyBlock"] = (
            capo_payment_cryptography.types.import_tr31_key_block._redact_sensitive(
                value["Tr31KeyBlock"]
            )
        )
    if "Tr34KeyBlock" in value:
        import capo_payment_cryptography.types.import_tr34_key_block

        out["Tr34KeyBlock"] = (
            capo_payment_cryptography.types.import_tr34_key_block._redact_sensitive(
                value["Tr34KeyBlock"]
            )
        )
    if "KeyCryptogram" in value:
        import capo_payment_cryptography.types.import_key_cryptogram

        out["KeyCryptogram"] = (
            capo_payment_cryptography.types.import_key_cryptogram._redact_sensitive(
                value["KeyCryptogram"]
            )
        )
    if "DiffieHellmanTr31KeyBlock" in value:
        import capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block

        out["DiffieHellmanTr31KeyBlock"] = (
            capo_payment_cryptography.types.import_diffie_hellman_tr31_key_block._redact_sensitive(
                value["DiffieHellmanTr31KeyBlock"]
            )
        )
    if "As2805KeyCryptogram" in value:
        import capo_payment_cryptography.types.import_as2805_key_cryptogram

        out["As2805KeyCryptogram"] = (
            capo_payment_cryptography.types.import_as2805_key_cryptogram._redact_sensitive(
                value["As2805KeyCryptogram"]
            )
        )
    return out
