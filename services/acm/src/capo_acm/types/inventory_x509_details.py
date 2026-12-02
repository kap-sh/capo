"""Generated from Smithy shape ``com.amazonaws.acm#InventoryX509Details``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.inventory_key_algorithm
    import capo_acm.types.issuance_type
    import capo_acm.types.key_size_bits
    import capo_acm.types.subject_alternative_name_list


class InventoryX509Details(TypedDict, closed=True):
    issuer: "str"
    """The issuer distinguished name, exactly as in the certificate."""
    serial_number: "str"
    """The serial number. Its format is not guaranteed: compare it, but do not parse it. Its format can differ from the format ACM or AWS Private CA reports for the same certificate."""
    not_before: "datetime.datetime"
    """The start of the validity period."""
    not_after: "datetime.datetime"
    """The end of the validity period."""
    subject_alternative_names: (
        "capo_acm.types.subject_alternative_name_list.SubjectAlternativeNameList"
    )
    """The subject alternative names."""
    key_algorithm: "capo_acm.types.inventory_key_algorithm.InventoryKeyAlgorithm"
    """The algorithm of the certificate's public key."""
    issuance_type: "capo_acm.types.issuance_type.IssuanceType"
    """How the certificate was issued or brought into AWS."""
    signature_algorithm: NotRequired["str"]
    """The algorithm the issuer used to sign the certificate, as read from the certificate, such as SHA256WITHRSA or SHA384WITHECDSA. The values are not a closed list. Certificates from any issuer can use any signature algorithm, and new algorithms are added over time. Absent when the algorithm was not recorded."""
    key_size_bits: NotRequired["capo_acm.types.key_size_bits.KeySizeBits"]
    """The size of the public key in bits."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryX509Details) -> dict:
    out: dict = {}
    out["Issuer"] = value["issuer"]
    out["SerialNumber"] = value["serial_number"]
    import capo_acm.types._prelude.timestamp

    out["NotBefore"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["not_before"]
    )
    import capo_acm.types._prelude.timestamp

    out["NotAfter"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["not_after"]
    )
    import capo_acm.types.subject_alternative_name_list

    out["SubjectAlternativeNames"] = (
        capo_acm.types.subject_alternative_name_list.serialize_aws_json_1_1(
            value["subject_alternative_names"]
        )
    )
    import capo_acm.types.inventory_key_algorithm

    out["KeyAlgorithm"] = capo_acm.types.inventory_key_algorithm.serialize_aws_json_1_1(
        value["key_algorithm"]
    )
    import capo_acm.types.issuance_type

    out["IssuanceType"] = capo_acm.types.issuance_type.serialize_aws_json_1_1(
        value["issuance_type"]
    )
    if "signature_algorithm" in value:
        out["SignatureAlgorithm"] = value["signature_algorithm"]
    if "key_size_bits" in value:
        out["KeySizeBits"] = value["key_size_bits"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryX509Details:
    out: InventoryX509Details = {}  # type: ignore[typeddict-item]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    else:
        out["issuer"] = ""
    if data.get("SerialNumber") is not None:
        out["serial_number"] = data["SerialNumber"]
    else:
        out["serial_number"] = ""
    if data.get("NotBefore") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_before"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotBefore"]
        )
    else:
        import datetime

        out["not_before"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("NotAfter") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_after"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotAfter"]
        )
    else:
        import datetime

        out["not_after"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("SubjectAlternativeNames") is not None:
        import capo_acm.types.subject_alternative_name_list

        out["subject_alternative_names"] = (
            capo_acm.types.subject_alternative_name_list.deserialize_aws_json_1_1(
                data["SubjectAlternativeNames"]
            )
        )
    else:
        out["subject_alternative_names"] = []
    if data.get("KeyAlgorithm") is not None:
        import capo_acm.types.inventory_key_algorithm

        out["key_algorithm"] = (
            capo_acm.types.inventory_key_algorithm.deserialize_aws_json_1_1(
                data["KeyAlgorithm"]
            )
        )
    else:
        import typing

        out["key_algorithm"] = typing.cast(
            "capo_acm.types.inventory_key_algorithm.InventoryKeyAlgorithm", ""
        )
    if data.get("IssuanceType") is not None:
        import capo_acm.types.issuance_type

        out["issuance_type"] = capo_acm.types.issuance_type.deserialize_aws_json_1_1(
            data["IssuanceType"]
        )
    else:
        import typing

        out["issuance_type"] = typing.cast(
            "capo_acm.types.issuance_type.IssuanceType", ""
        )
    if data.get("SignatureAlgorithm") is not None:
        out["signature_algorithm"] = data["SignatureAlgorithm"]
    if data.get("KeySizeBits") is not None:
        out["key_size_bits"] = data["KeySizeBits"]
    return out
