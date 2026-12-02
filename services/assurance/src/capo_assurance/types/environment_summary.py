"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_id
    import capo_assurance.types.environment_name
    import capo_assurance.types.environment_status
    import capo_assurance.types.resource_arn


class EnvironmentSummary(TypedDict, closed=True):
    environment_id: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The unique identifier of the environment.</p>"""
    environment_name: "capo_assurance.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The ARN of this governance environment.</p>"""
    status: "capo_assurance.types.environment_status.EnvironmentStatus"
    """<p>The current lifecycle state of the environment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnvironmentSummary) -> dict:
    out: dict = {}
    out["environmentId"] = value["environment_id"]
    out["environmentName"] = value["environment_name"]
    out["environmentArn"] = value["environment_arn"]
    import capo_assurance.types.environment_status

    out["status"] = capo_assurance.types.environment_status.serialize_cbor(
        value["status"]
    )
    return out


def deserialize_cbor(data: dict) -> EnvironmentSummary:
    out: EnvironmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.environment_status

        out["status"] = capo_assurance.types.environment_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.environment_status.EnvironmentStatus", ""
        )
    return out
