"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TopContributorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.top_contributor

TopContributorList: TypeAlias = list[
    "capo_cloudwatchomni.types.top_contributor.TopContributor"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TopContributorList) -> list:
    import capo_cloudwatchomni.types.top_contributor

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.top_contributor.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TopContributorList:
    import capo_cloudwatchomni.types.top_contributor

    out: TopContributorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.top_contributor.deserialize_cbor(item))
    return out
