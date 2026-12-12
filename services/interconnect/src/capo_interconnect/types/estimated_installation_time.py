"""Generated from Smithy shape ``com.amazonaws.interconnect#EstimatedInstallationTime``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.estimated_installation_time_unit


class EstimatedInstallationTime(TypedDict, closed=True):
    min: "int"
    """<p>The low end of the estimated range.</p>"""
    max: "int"
    """<p>The high end of the estimated range.</p>"""
    unit: "capo_interconnect.types.estimated_installation_time_unit.EstimatedInstallationTimeUnit"
    """<p>The unit of the range. Possible values:</p> <ul> <li> <p> <code>CALENDAR_DAYS</code> – Calendar days.</p> </li> <li> <p> <code>BUSINESS_DAYS</code> – Business days.</p> </li> <li> <p> <code>WEEKS</code> – Weeks.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EstimatedInstallationTime) -> dict:
    out: dict = {}
    out["min"] = value["min"]
    out["max"] = value["max"]
    import capo_interconnect.types.estimated_installation_time_unit

    out["unit"] = (
        capo_interconnect.types.estimated_installation_time_unit.serialize_aws_json_1_0(
            value["unit"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> EstimatedInstallationTime:
    out: EstimatedInstallationTime = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    else:
        out["min"] = 0
    if data.get("max") is not None:
        out["max"] = data["max"]
    else:
        out["max"] = 0
    if data.get("unit") is not None:
        import capo_interconnect.types.estimated_installation_time_unit

        out["unit"] = (
            capo_interconnect.types.estimated_installation_time_unit.deserialize_aws_json_1_0(
                data["unit"]
            )
        )
    else:
        import typing

        out["unit"] = typing.cast(
            "capo_interconnect.types.estimated_installation_time_unit.EstimatedInstallationTimeUnit",
            "",
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EstimatedInstallationTime) -> dict:
    out: dict = {}
    out["min"] = value["min"]
    out["max"] = value["max"]
    import capo_interconnect.types.estimated_installation_time_unit

    out["unit"] = (
        capo_interconnect.types.estimated_installation_time_unit.serialize_cbor(
            value["unit"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> EstimatedInstallationTime:
    out: EstimatedInstallationTime = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    else:
        out["min"] = 0
    if data.get("max") is not None:
        out["max"] = data["max"]
    else:
        out["max"] = 0
    if data.get("unit") is not None:
        import capo_interconnect.types.estimated_installation_time_unit

        out["unit"] = (
            capo_interconnect.types.estimated_installation_time_unit.deserialize_cbor(
                data["unit"]
            )
        )
    else:
        import typing

        out["unit"] = typing.cast(
            "capo_interconnect.types.estimated_installation_time_unit.EstimatedInstallationTimeUnit",
            "",
        )
    return out
