"""Generated from Smithy shape ``com.amazonaws.backupsearch#StartSearchJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_backupsearch.types.generic_id
    import capo_backupsearch.types.search_job_arn


class StartSearchJobOutput(TypedDict, closed=True):
    search_job_arn: NotRequired["capo_backupsearch.types.search_job_arn.SearchJobArn"]
    """<p>The unique string that identifies the Amazon Resource Name (ARN) of the specified search job.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The date and time that a job was created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CompletionTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    search_job_identifier: NotRequired["capo_backupsearch.types.generic_id.GenericId"]
    """<p>The unique string that specifies the search job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSearchJobOutput:
    out: StartSearchJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("SearchJobArn") is not None:
        out["search_job_arn"] = data["SearchJobArn"]
    if data.get("CreationTime") is not None:
        import capo_backupsearch.types._prelude.timestamp

        out["creation_time"] = (
            capo_backupsearch.types._prelude.timestamp._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("SearchJobIdentifier") is not None:
        out["search_job_identifier"] = data["SearchJobIdentifier"]
    return out
