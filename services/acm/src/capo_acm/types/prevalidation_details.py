"""Generated from Smithy shape ``com.amazonaws.acm#PrevalidationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.dns_prevalidation_details


class PrevalidationDetailsDnsPrevalidationMember(TypedDict, closed=True):
    DnsPrevalidation: "capo_acm.types.dns_prevalidation_details.DnsPrevalidationDetails"


PrevalidationDetails: TypeAlias = (
    PrevalidationDetailsDnsPrevalidationMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PrevalidationDetails:
    if data.get("DnsPrevalidation") is not None:
        import capo_acm.types.dns_prevalidation_details

        return {
            "DnsPrevalidation": capo_acm.types.dns_prevalidation_details._deserialize_aws_json_1_1(
                data["DnsPrevalidation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrevalidationDetails: no recognized variant key")
