"""Generated from Smithy shape ``com.amazonaws.evs#CreateEnvironmentHostResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.environment_summary
    import capo_evs.types.host


class CreateEnvironmentHostResponse(TypedDict, closed=True):
    environment_summary: NotRequired[
        "capo_evs.types.environment_summary.EnvironmentSummary"
    ]
    """<p>A summary of the environment that the host is created in.</p>"""
    host: NotRequired["capo_evs.types.host.Host"]
    """<p>A description of the created host.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateEnvironmentHostResponse:
    out: CreateEnvironmentHostResponse = {}  # type: ignore[typeddict-item]
    if data.get("environmentSummary") is not None:
        import capo_evs.types.environment_summary

        out["environment_summary"] = (
            capo_evs.types.environment_summary._deserialize_aws_json_1_0(
                data["environmentSummary"]
            )
        )
    if data.get("host") is not None:
        import capo_evs.types.host

        out["host"] = capo_evs.types.host._deserialize_aws_json_1_0(data["host"])
    return out
