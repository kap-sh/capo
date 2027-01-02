"""Generated from Smithy shape ``com.amazonaws.snowball#JobListEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snowball.types.job_list_entry

JobListEntryList: TypeAlias = list["capo_snowball.types.job_list_entry.JobListEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobListEntryList:
    import capo_snowball.types.job_list_entry

    out: JobListEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.job_list_entry._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> JobListEntryList:
    import capo_snowball.types.job_list_entry

    out: JobListEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_snowball.types.job_list_entry._deserialize_cbor(item))
    return out
