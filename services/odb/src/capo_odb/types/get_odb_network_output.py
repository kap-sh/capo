"""Generated from Smithy shape ``com.amazonaws.odb#GetOdbNetworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.odb_network


class GetOdbNetworkOutput(TypedDict, closed=True):
    odb_network: NotRequired["capo_odb.types.odb_network.OdbNetwork"]
    """<p>The ODB network.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetOdbNetworkOutput:
    out: GetOdbNetworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("odbNetwork") is not None:
        import capo_odb.types.odb_network

        out["odb_network"] = capo_odb.types.odb_network._deserialize_aws_json_1_0(
            data["odbNetwork"]
        )
    return out
