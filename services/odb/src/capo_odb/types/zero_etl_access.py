"""Generated from Smithy shape ``com.amazonaws.odb#ZeroEtlAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.managed_resource_status


class ZeroEtlAccess(TypedDict, closed=True):
    status: NotRequired["capo_odb.types.managed_resource_status.ManagedResourceStatus"]
    """<p>The status of the Zero-ETL access.</p>"""
    cidr: NotRequired["str"]
    """<p>The CIDR block for the Zero-ETL access.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ZeroEtlAccess:
    out: ZeroEtlAccess = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_odb.types.managed_resource_status

        out["status"] = (
            capo_odb.types.managed_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("cidr") is not None:
        out["cidr"] = data["cidr"]
    return out
