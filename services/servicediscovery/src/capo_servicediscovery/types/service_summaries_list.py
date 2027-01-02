"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.service_summary

ServiceSummariesList: TypeAlias = list[
    "capo_servicediscovery.types.service_summary.ServiceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceSummariesList:
    import capo_servicediscovery.types.service_summary

    out: ServiceSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_servicediscovery.types.service_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ServiceSummariesList:
    import capo_servicediscovery.types.service_summary

    out: ServiceSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_servicediscovery.types.service_summary._deserialize_cbor(item))
    return out
