"""Generated from Smithy shape ``com.amazonaws.appstream#NetworkOptimizerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.network_optimizer_status


class NetworkOptimizerConfiguration(TypedDict, closed=True):
    status: NotRequired[
        "capo_appstream.types.network_optimizer_status.NetworkOptimizerStatus"
    ]
    """<p>Specifies whether network optimization is enabled for the stack. ENABLED corresponds to Always on in the console, and DISABLED corresponds to Always off.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NetworkOptimizerConfiguration) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_appstream.types.network_optimizer_status

        out["Status"] = (
            capo_appstream.types.network_optimizer_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> NetworkOptimizerConfiguration:
    out: NetworkOptimizerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_appstream.types.network_optimizer_status

        out["status"] = (
            capo_appstream.types.network_optimizer_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NetworkOptimizerConfiguration) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_appstream.types.network_optimizer_status

        out["Status"] = capo_appstream.types.network_optimizer_status._serialize_cbor(
            value["status"]
        )
    return out


def _deserialize_cbor(data: dict) -> NetworkOptimizerConfiguration:
    out: NetworkOptimizerConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_appstream.types.network_optimizer_status

        out["status"] = capo_appstream.types.network_optimizer_status._deserialize_cbor(
            data["Status"]
        )
    return out
