"""Generated from Smithy shape ``com.amazonaws.codepipeline#ThirdPartyJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.third_party_job

ThirdPartyJobList: TypeAlias = list[
    "capo_codepipeline.types.third_party_job.ThirdPartyJob"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ThirdPartyJobList:
    import capo_codepipeline.types.third_party_job

    out: ThirdPartyJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.third_party_job._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ThirdPartyJobList:
    import capo_codepipeline.types.third_party_job

    out: ThirdPartyJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.third_party_job._deserialize_cbor(item))
    return out
