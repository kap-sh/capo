"""Generated from Smithy shape ``com.amazonaws.evs#GetEnvironmentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.environment


class GetEnvironmentResponse(TypedDict, closed=True):
    environment: NotRequired["capo_evs.types.environment.Environment"]
    """<p>A description of the requested environment.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetEnvironmentResponse:
    out: GetEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_evs.types.environment

        out["environment"] = capo_evs.types.environment._deserialize_aws_json_1_0(
            data["environment"]
        )
    return out


def _redact_sensitive(value: GetEnvironmentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment" in value:
        import capo_evs.types.environment

        out["environment"] = capo_evs.types.environment._redact_sensitive(
            value["environment"]
        )
    return out
