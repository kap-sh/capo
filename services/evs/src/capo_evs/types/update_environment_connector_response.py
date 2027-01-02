"""Generated from Smithy shape ``com.amazonaws.evs#UpdateEnvironmentConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.connector


class UpdateEnvironmentConnectorResponse(TypedDict, closed=True):
    connector: NotRequired["capo_evs.types.connector.Connector"]
    """<p>A description of the updated connector.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateEnvironmentConnectorResponse:
    out: UpdateEnvironmentConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("connector") is not None:
        import capo_evs.types.connector

        out["connector"] = capo_evs.types.connector._deserialize_aws_json_1_0(
            data["connector"]
        )
    return out
