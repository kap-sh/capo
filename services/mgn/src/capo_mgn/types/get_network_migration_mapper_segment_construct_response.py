"""Generated from Smithy shape ``com.amazonaws.mgn#GetNetworkMigrationMapperSegmentConstructResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_mapper_segment_construct


class GetNetworkMigrationMapperSegmentConstructResponse(TypedDict, closed=True):
    construct: NotRequired[
        "capo_mgn.types.network_migration_mapper_segment_construct.NetworkMigrationMapperSegmentConstruct"
    ]
    """<p>The construct metadata including type, name, and configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkMigrationMapperSegmentConstructResponse:
    out: GetNetworkMigrationMapperSegmentConstructResponse = {}  # type: ignore[typeddict-item]
    if data.get("construct") is not None:
        import capo_mgn.types.network_migration_mapper_segment_construct

        out["construct"] = (
            capo_mgn.types.network_migration_mapper_segment_construct._deserialize_json(
                data["construct"]
            )
        )
    return out
