"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#Vpc``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__list_of__string


class Vpc(TypedDict, closed=True):
    security_groups: NotRequired[
        "capo_kafkaconnect.types.__list_of__string.__listOf__string"
    ]
    """<p>The security groups for the connector.</p>"""
    subnets: "capo_kafkaconnect.types.__list_of__string.__listOf__string"
    """<p>The subnets for the connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Vpc) -> dict:
    out: dict = {}
    if "security_groups" in value:
        import capo_kafkaconnect.types.__list_of__string

        out["securityGroups"] = (
            capo_kafkaconnect.types.__list_of__string._serialize_json(
                value["security_groups"]
            )
        )
    import capo_kafkaconnect.types.__list_of__string

    out["subnets"] = capo_kafkaconnect.types.__list_of__string._serialize_json(
        value["subnets"]
    )
    return out
