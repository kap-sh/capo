"""Generated from Smithy shape ``com.amazonaws.iot#CustomCodeSigning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.code_signing_certificate_chain
    import capo_iot.types.code_signing_signature
    import capo_iot.types.hash_algorithm
    import capo_iot.types.signature_algorithm


class CustomCodeSigning(TypedDict, closed=True):
    signature: NotRequired["capo_iot.types.code_signing_signature.CodeSigningSignature"]
    """<p>The signature for the file.</p>"""
    certificate_chain: NotRequired[
        "capo_iot.types.code_signing_certificate_chain.CodeSigningCertificateChain"
    ]
    """<p>The certificate chain.</p>"""
    hash_algorithm: NotRequired["capo_iot.types.hash_algorithm.HashAlgorithm"]
    """<p>The hash algorithm used to code sign the file. You can use a string as the algorithm name if the target over-the-air (OTA) update devices are able to verify the signature that was generated using the same signature algorithm. For example, FreeRTOS uses <code>SHA256</code> or <code>SHA1</code>, so you can pass either of them based on which was used for generating the signature.</p>"""
    signature_algorithm: NotRequired[
        "capo_iot.types.signature_algorithm.SignatureAlgorithm"
    ]
    """<p>The signature algorithm used to code sign the file. You can use a string as the algorithm name if the target over-the-air (OTA) update devices are able to verify the signature that was generated using the same signature algorithm. For example, FreeRTOS uses <code>ECDSA</code> or <code>RSA</code>, so you can pass either of them based on which was used for generating the signature.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomCodeSigning) -> dict:
    out: dict = {}
    if "signature" in value:
        import capo_iot.types.code_signing_signature

        out["signature"] = capo_iot.types.code_signing_signature._serialize_json(
            value["signature"]
        )
    if "certificate_chain" in value:
        import capo_iot.types.code_signing_certificate_chain

        out["certificateChain"] = (
            capo_iot.types.code_signing_certificate_chain._serialize_json(
                value["certificate_chain"]
            )
        )
    if "hash_algorithm" in value:
        out["hashAlgorithm"] = value["hash_algorithm"]
    if "signature_algorithm" in value:
        out["signatureAlgorithm"] = value["signature_algorithm"]
    return out


def _deserialize_json(data: dict) -> CustomCodeSigning:
    out: CustomCodeSigning = {}  # type: ignore[typeddict-item]
    if data.get("signature") is not None:
        import capo_iot.types.code_signing_signature

        out["signature"] = capo_iot.types.code_signing_signature._deserialize_json(
            data["signature"]
        )
    if data.get("certificateChain") is not None:
        import capo_iot.types.code_signing_certificate_chain

        out["certificate_chain"] = (
            capo_iot.types.code_signing_certificate_chain._deserialize_json(
                data["certificateChain"]
            )
        )
    if data.get("hashAlgorithm") is not None:
        out["hash_algorithm"] = data["hashAlgorithm"]
    if data.get("signatureAlgorithm") is not None:
        out["signature_algorithm"] = data["signatureAlgorithm"]
    return out
