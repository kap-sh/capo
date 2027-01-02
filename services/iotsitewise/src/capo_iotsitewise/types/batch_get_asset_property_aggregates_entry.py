"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyAggregatesEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.aggregate_types
    import capo_iotsitewise.types.asset_property_alias
    import capo_iotsitewise.types.entry_id
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.qualities
    import capo_iotsitewise.types.resolution
    import capo_iotsitewise.types.time_ordering
    import capo_iotsitewise.types.timestamp


class BatchGetAssetPropertyAggregatesEntry(TypedDict, closed=True):
    entry_id: "capo_iotsitewise.types.entry_id.EntryId"
    """<p>The ID of the entry.</p>"""
    asset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset in which the asset property was created.</p>"""
    property_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset property, in UUID format.</p>"""
    property_alias: NotRequired[
        "capo_iotsitewise.types.asset_property_alias.AssetPropertyAlias"
    ]
    """<p>The alias that identifies the property, such as an OPC-UA server data stream path (for example, <code>/company/windfarm/3/turbine/7/temperature</code>). For more information, see <a href="https://docs.aws.amazon.com/iot-sitewise/latest/userguide/connect-data-streams.html">Mapping industrial data streams to asset properties</a> in the <i>IoT SiteWise User Guide</i>.</p>"""
    aggregate_types: "capo_iotsitewise.types.aggregate_types.AggregateTypes"
    """<p>The data aggregating function.</p>"""
    resolution: "capo_iotsitewise.types.resolution.Resolution"
    """<p>The time interval over which to aggregate data.</p>"""
    start_date: "capo_iotsitewise.types.timestamp.Timestamp"
    """<p>The exclusive start of the range from which to query historical data, expressed in seconds in Unix epoch time.</p>"""
    end_date: "capo_iotsitewise.types.timestamp.Timestamp"
    """<p>The inclusive end of the range from which to query historical data, expressed in seconds in Unix epoch time.</p>"""
    qualities: NotRequired["capo_iotsitewise.types.qualities.Qualities"]
    """<p>The quality by which to filter asset data.</p>"""
    time_ordering: NotRequired["capo_iotsitewise.types.time_ordering.TimeOrdering"]
    """<p>The chronological sorting order of the requested information.</p> <p>Default: <code>ASCENDING</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetAssetPropertyAggregatesEntry) -> dict:
    out: dict = {}
    out["entryId"] = value["entry_id"]
    if "asset_id" in value:
        out["assetId"] = value["asset_id"]
    if "property_id" in value:
        out["propertyId"] = value["property_id"]
    if "property_alias" in value:
        out["propertyAlias"] = value["property_alias"]
    import capo_iotsitewise.types.aggregate_types

    out["aggregateTypes"] = capo_iotsitewise.types.aggregate_types._serialize_json(
        value["aggregate_types"]
    )
    out["resolution"] = value["resolution"]
    import capo_iotsitewise.types.timestamp

    out["startDate"] = capo_iotsitewise.types.timestamp._serialize_json(
        value["start_date"]
    )
    import capo_iotsitewise.types.timestamp

    out["endDate"] = capo_iotsitewise.types.timestamp._serialize_json(value["end_date"])
    if "qualities" in value:
        import capo_iotsitewise.types.qualities

        out["qualities"] = capo_iotsitewise.types.qualities._serialize_json(
            value["qualities"]
        )
    if "time_ordering" in value:
        import capo_iotsitewise.types.time_ordering

        out["timeOrdering"] = capo_iotsitewise.types.time_ordering._serialize_json(
            value["time_ordering"]
        )
    return out
