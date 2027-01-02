"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeSourceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.source_collection_status


class DataLakeSourceStatus(TypedDict, closed=True):
    resource: NotRequired["str"]
    """<p>Defines path the stored logs are available which has information on your systems, applications, and services.</p>"""
    status: NotRequired[
        "capo_securitylake.types.source_collection_status.SourceCollectionStatus"
    ]
    """<p>The health status of services, including error codes and patterns.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataLakeSourceStatus:
    out: DataLakeSourceStatus = {}  # type: ignore[typeddict-item]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("status") is not None:
        import capo_securitylake.types.source_collection_status

        out["status"] = (
            capo_securitylake.types.source_collection_status._deserialize_json(
                data["status"]
            )
        )
    return out
