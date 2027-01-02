"""Generated from Smithy shape ``com.amazonaws.evs#DeleteEnvironmentConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.connector
    import capo_evs.types.environment_summary


class DeleteEnvironmentConnectorResponse(TypedDict, closed=True):
    connector: NotRequired["capo_evs.types.connector.Connector"]
    """<p>A description of the deleted connector.</p>"""
    environment_summary: NotRequired[
        "capo_evs.types.environment_summary.EnvironmentSummary"
    ]
    """<p>A summary of the environment that the connector was deleted from.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteEnvironmentConnectorResponse:
    out: DeleteEnvironmentConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("connector") is not None:
        import capo_evs.types.connector

        out["connector"] = capo_evs.types.connector._deserialize_aws_json_1_0(
            data["connector"]
        )
    if data.get("environmentSummary") is not None:
        import capo_evs.types.environment_summary

        out["environment_summary"] = (
            capo_evs.types.environment_summary._deserialize_aws_json_1_0(
                data["environmentSummary"]
            )
        )
    return out
