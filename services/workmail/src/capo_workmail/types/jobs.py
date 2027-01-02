"""Generated from Smithy shape ``com.amazonaws.workmail#Jobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.mailbox_export_job

Jobs: TypeAlias = list["capo_workmail.types.mailbox_export_job.MailboxExportJob"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Jobs:
    import capo_workmail.types.mailbox_export_job

    out: Jobs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.mailbox_export_job._deserialize_aws_json_1_1(item)
        )
    return out
