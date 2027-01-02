"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.discovery_failure_reason
    import capo_apiportal.types.discovery_source
    import capo_apiportal.types.discovery_status_value


class DiscoveryStatus(TypedDict, closed=True):
    account_id: NotRequired["capo_apiportal.types.account_id.AccountId"]
    """The AWS account ID the status applies to."""
    discovery_source: "capo_apiportal.types.discovery_source.DiscoverySource"
    status: "capo_apiportal.types.discovery_status_value.DiscoveryStatusValue"
    """The current state of discovery for this source."""
    failure_reason: NotRequired[
        "capo_apiportal.types.discovery_failure_reason.DiscoveryFailureReason"
    ]
    """Typed reason for failure, present only when `status` is `FAILED`"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DiscoveryStatus:
    out: DiscoveryStatus = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("discoverySource") is not None:
        import capo_apiportal.types.discovery_source

        out["discovery_source"] = (
            capo_apiportal.types.discovery_source._deserialize_json(
                data["discoverySource"]
            )
        )
    else:
        import typing

        out["discovery_source"] = typing.cast(
            "capo_apiportal.types.discovery_source.DiscoverySource", ""
        )
    if data.get("status") is not None:
        import capo_apiportal.types.discovery_status_value

        out["status"] = capo_apiportal.types.discovery_status_value._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_apiportal.types.discovery_status_value.DiscoveryStatusValue", ""
        )
    if data.get("failureReason") is not None:
        import capo_apiportal.types.discovery_failure_reason

        out["failure_reason"] = (
            capo_apiportal.types.discovery_failure_reason._deserialize_json(
                data["failureReason"]
            )
        )
    return out
