"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerPortConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.container_port_range_list


class ContainerPortConfiguration(TypedDict, closed=True):
    container_port_ranges: NotRequired[
        "capo_gamelift.types.container_port_range_list.ContainerPortRangeList"
    ]
    """<p>A set of one or more container port number ranges. The ranges can't overlap if the ranges' network protocols are the same. Overlapping ranges with different protocols is allowed but not recommended. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerPortConfiguration) -> dict:
    out: dict = {}
    if "container_port_ranges" in value:
        import capo_gamelift.types.container_port_range_list

        out["ContainerPortRanges"] = (
            capo_gamelift.types.container_port_range_list._serialize_aws_json_1_1(
                value["container_port_ranges"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ContainerPortConfiguration:
    out: ContainerPortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ContainerPortRanges") is not None:
        import capo_gamelift.types.container_port_range_list

        out["container_port_ranges"] = (
            capo_gamelift.types.container_port_range_list._deserialize_aws_json_1_1(
                data["ContainerPortRanges"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerPortConfiguration) -> dict:
    out: dict = {}
    if "container_port_ranges" in value:
        import capo_gamelift.types.container_port_range_list

        out["ContainerPortRanges"] = (
            capo_gamelift.types.container_port_range_list._serialize_cbor(
                value["container_port_ranges"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> ContainerPortConfiguration:
    out: ContainerPortConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ContainerPortRanges") is not None:
        import capo_gamelift.types.container_port_range_list

        out["container_port_ranges"] = (
            capo_gamelift.types.container_port_range_list._deserialize_cbor(
                data["ContainerPortRanges"]
            )
        )
    return out


def _redact_sensitive(value: ContainerPortConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "container_port_ranges" in value:
        import capo_gamelift.types.container_port_range_list

        out["container_port_ranges"] = (
            capo_gamelift.types.container_port_range_list._redact_sensitive(
                value["container_port_ranges"]
            )
        )
    return out
