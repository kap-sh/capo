"""Generated from Smithy shape ``com.amazonaws.iotsitewise#GetAssetPropertyValueHistoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_alias
    import capo_iotsitewise.types.get_asset_property_value_history_max_results
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.next_token
    import capo_iotsitewise.types.qualities
    import capo_iotsitewise.types.time_ordering
    import capo_iotsitewise.types.timestamp


class GetAssetPropertyValueHistoryRequest(TypedDict, closed=True):
    asset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset, in UUID format.</p>"""
    property_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset property, in UUID format.</p>"""
    property_alias: NotRequired[
        "capo_iotsitewise.types.asset_property_alias.AssetPropertyAlias"
    ]
    """<p>The alias that identifies the property, such as an OPC-UA server data stream path (for example, <code>/company/windfarm/3/turbine/7/temperature</code>). For more information, see <a href="https://docs.aws.amazon.com/iot-sitewise/latest/userguide/connect-data-streams.html">Mapping industrial data streams to asset properties</a> in the <i>IoT SiteWise User Guide</i>.</p>"""
    start_date: NotRequired["capo_iotsitewise.types.timestamp.Timestamp"]
    """<p>The exclusive start of the range from which to query historical data, expressed in seconds in Unix epoch time.</p>"""
    end_date: NotRequired["capo_iotsitewise.types.timestamp.Timestamp"]
    """<p>The inclusive end of the range from which to query historical data, expressed in seconds in Unix epoch time.</p>"""
    qualities: NotRequired["capo_iotsitewise.types.qualities.Qualities"]
    """<p>The quality by which to filter asset data.</p>"""
    time_ordering: NotRequired["capo_iotsitewise.types.time_ordering.TimeOrdering"]
    """<p>The chronological sorting order of the requested information.</p> <p>Default: <code>ASCENDING</code> </p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results.</p>"""
    max_results: NotRequired[
        "capo_iotsitewise.types.get_asset_property_value_history_max_results.GetAssetPropertyValueHistoryMaxResults"
    ]
    """<p>The maximum number of results to return for each paginated request. A result set is returned in the two cases, whichever occurs first.</p> <ul> <li> <p>The size of the result set is equal to 4 MB.</p> </li> <li> <p>The number of data points in the result set is equal to the value of <code>maxResults</code>. The maximum value of <code>maxResults</code> is 20000.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAssetPropertyValueHistoryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAssetPropertyValueHistoryRequest:
    out: GetAssetPropertyValueHistoryRequest = {}  # type: ignore[typeddict-item]
    if data.get("assetId") is not None:
        out["asset_id"] = data["assetId"]
    if data.get("propertyId") is not None:
        out["property_id"] = data["propertyId"]
    if data.get("propertyAlias") is not None:
        out["property_alias"] = data["propertyAlias"]
    if data.get("startDate") is not None:
        import capo_iotsitewise.types.timestamp

        out["start_date"] = capo_iotsitewise.types.timestamp.deserialize_json(
            data["startDate"]
        )
    if data.get("endDate") is not None:
        import capo_iotsitewise.types.timestamp

        out["end_date"] = capo_iotsitewise.types.timestamp.deserialize_json(
            data["endDate"]
        )
    if data.get("qualities") is not None:
        import capo_iotsitewise.types.qualities

        out["qualities"] = capo_iotsitewise.types.qualities.deserialize_json(
            data["qualities"]
        )
    if data.get("timeOrdering") is not None:
        import capo_iotsitewise.types.time_ordering

        out["time_ordering"] = capo_iotsitewise.types.time_ordering.deserialize_json(
            data["timeOrdering"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
