"""Generated from Smithy shape ``com.amazonaws.kafka#Tls``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__list_of__string


class Tls(TypedDict, closed=True):
    certificate_authority_arn_list: NotRequired[
        "capo_kafka.types.__list_of__string.__listOf__string"
    ]
    """<p>List of ACM Certificate Authority ARNs.</p>"""
    enabled: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Specifies whether you want to turn on or turn off TLS authentication.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Tls) -> dict:
    out: dict = {}
    if "certificate_authority_arn_list" in value:
        import capo_kafka.types.__list_of__string

        out["certificateAuthorityArnList"] = (
            capo_kafka.types.__list_of__string._serialize_json(
                value["certificate_authority_arn_list"]
            )
        )
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> Tls:
    out: Tls = {}  # type: ignore[typeddict-item]
    if data.get("certificateAuthorityArnList") is not None:
        import capo_kafka.types.__list_of__string

        out["certificate_authority_arn_list"] = (
            capo_kafka.types.__list_of__string._deserialize_json(
                data["certificateAuthorityArnList"]
            )
        )
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
