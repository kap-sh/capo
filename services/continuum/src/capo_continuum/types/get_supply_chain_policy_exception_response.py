"""Generated from Smithy shape ``com.amazonaws.continuum#GetSupplyChainPolicyExceptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.exception_status
    import capo_continuum.types.policy_exception_arn
    import capo_continuum.types.policy_exception_id
    import capo_continuum.types.supply_chain_policy_exception
    import capo_continuum.types.tag_map


class GetSupplyChainPolicyExceptionResponse(TypedDict, closed=True):
    id: "capo_continuum.types.policy_exception_id.PolicyExceptionId"
    """<p>The ID of the policy exception.</p>"""
    arn: "capo_continuum.types.policy_exception_arn.PolicyExceptionArn"
    """<p>The ARN of the policy exception.</p>"""
    exception: (
        "capo_continuum.types.supply_chain_policy_exception.SupplyChainPolicyException"
    )
    """<p>The definition of the policy exception.</p>"""
    status: "capo_continuum.types.exception_status.ExceptionStatus"
    """<p>Computed from expiresAt at read time.</p>"""
    created_at: "datetime.datetime"
    """<p>The time the policy exception was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time the policy exception was last updated.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>The tags on the policy exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSupplyChainPolicyExceptionResponse:
    out: GetSupplyChainPolicyExceptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("exception") is not None:
        import capo_continuum.types.supply_chain_policy_exception

        out["exception"] = (
            capo_continuum.types.supply_chain_policy_exception._deserialize_json(
                data["exception"]
            )
        )
    else:
        raise DeserializationError(
            "GetSupplyChainPolicyExceptionResponse.exception required"
        )
    if data.get("status") is not None:
        import capo_continuum.types.exception_status

        out["status"] = capo_continuum.types.exception_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.exception_status.ExceptionStatus", ""
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._deserialize_json(data["tags"])
    return out
