"""Generated from Smithy shape ``com.amazonaws.amplify#GenerateAccessLogsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.domain_name
    import capo_amplify.types.end_time
    import capo_amplify.types.start_time


class GenerateAccessLogsRequest(TypedDict, closed=True):
    start_time: NotRequired["capo_amplify.types.start_time.StartTime"]
    """<p>The time at which the logs should start. The time range specified is inclusive of the start time. </p>"""
    end_time: NotRequired["capo_amplify.types.end_time.EndTime"]
    """<p>The time at which the logs should end. The time range specified is inclusive of the end time. </p>"""
    domain_name: "capo_amplify.types.domain_name.DomainName"
    """<p>The name of the domain. </p>"""
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique ID for an Amplify app. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GenerateAccessLogsRequest) -> dict:
    out: dict = {}
    if "start_time" in value:
        import capo_amplify.types.start_time

        out["startTime"] = capo_amplify.types.start_time._serialize_json(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_amplify.types.end_time

        out["endTime"] = capo_amplify.types.end_time._serialize_json(value["end_time"])
    out["domainName"] = value["domain_name"]
    return out
