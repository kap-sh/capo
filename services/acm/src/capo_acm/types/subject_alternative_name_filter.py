"""Generated from Smithy shape ``com.amazonaws.acm#SubjectAlternativeNameFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.dns_name_filter


class SubjectAlternativeNameFilterDnsNameMember(TypedDict, closed=True):
    DnsName: "capo_acm.types.dns_name_filter.DnsNameFilter"


SubjectAlternativeNameFilter: TypeAlias = (
    SubjectAlternativeNameFilterDnsNameMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubjectAlternativeNameFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SubjectAlternativeNameFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DnsName" in value:
        import capo_acm.types.dns_name_filter

        return {
            "DnsName": capo_acm.types.dns_name_filter._serialize_aws_json_1_1(
                value["DnsName"]
            )
        }
    else:
        raise SerializationError("SubjectAlternativeNameFilter: no variant present")
