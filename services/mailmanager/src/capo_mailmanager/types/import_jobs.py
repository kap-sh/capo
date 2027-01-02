"""Generated from Smithy shape ``com.amazonaws.mailmanager#ImportJobs``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.import_job

ImportJobs: TypeAlias = list["capo_mailmanager.types.import_job.ImportJob"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ImportJobs:
    import capo_mailmanager.types.import_job

    out: ImportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.import_job._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ImportJobs:
    import capo_mailmanager.types.import_job

    out: ImportJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.import_job._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ImportJobs) -> list[Any]:
    import capo_mailmanager.types.import_job

    return [capo_mailmanager.types.import_job._redact_sensitive(item) for item in value]
