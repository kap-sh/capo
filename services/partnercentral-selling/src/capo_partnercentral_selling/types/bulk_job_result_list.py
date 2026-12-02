"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkJobResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_result

BulkJobResultList: TypeAlias = list[
    "capo_partnercentral_selling.types.bulk_job_result.BulkJobResult"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BulkJobResultList) -> list:
    import capo_partnercentral_selling.types.bulk_job_result

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.bulk_job_result.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BulkJobResultList:
    import capo_partnercentral_selling.types.bulk_job_result

    out: BulkJobResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.bulk_job_result.deserialize_aws_json_1_0(
                item
            )
        )
    return out
