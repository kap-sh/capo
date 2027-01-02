"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeContainerFleetOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.container_fleet


class DescribeContainerFleetOutput(TypedDict, closed=True):
    container_fleet: NotRequired["capo_gamelift.types.container_fleet.ContainerFleet"]
    """<p>The properties for the requested container fleet, including current status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeContainerFleetOutput:
    out: DescribeContainerFleetOutput = {}  # type: ignore[typeddict-item]
    if data.get("ContainerFleet") is not None:
        import capo_gamelift.types.container_fleet

        out["container_fleet"] = (
            capo_gamelift.types.container_fleet._deserialize_aws_json_1_1(
                data["ContainerFleet"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeContainerFleetOutput:
    out: DescribeContainerFleetOutput = {}  # type: ignore[typeddict-item]
    if data.get("ContainerFleet") is not None:
        import capo_gamelift.types.container_fleet

        out["container_fleet"] = capo_gamelift.types.container_fleet._deserialize_cbor(
            data["ContainerFleet"]
        )
    return out


def _redact_sensitive(value: DescribeContainerFleetOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "container_fleet" in value:
        import capo_gamelift.types.container_fleet

        out["container_fleet"] = capo_gamelift.types.container_fleet._redact_sensitive(
            value["container_fleet"]
        )
    return out
