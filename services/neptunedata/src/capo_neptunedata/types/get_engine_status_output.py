"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetEngineStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.document_valued_map
    import capo_neptunedata.types.query_language_version
    import capo_neptunedata.types.string_valued_map


class GetEngineStatusOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>Set to <code>healthy</code> if the instance is not experiencing problems. If the instance is recovering from a crash or from being rebooted and there are active transactions running from the latest server shutdown, status is set to <code>recovery</code>.</p>"""
    start_time: NotRequired["str"]
    """<p>Set to the UTC time at which the current server process started.</p>"""
    db_engine_version: NotRequired["str"]
    """<p>Set to the Neptune engine version running on your DB cluster. If this engine version has been manually patched since it was released, the version number is prefixed by <code>Patch-</code>.</p>"""
    role: NotRequired["str"]
    """<p>Set to <code>reader</code> if the instance is a read-replica, or to <code>writer</code> if the instance is the primary instance.</p>"""
    dfe_query_engine: NotRequired["str"]
    """<p>Set to <code>enabled</code> if the DFE engine is fully enabled, or to <code>viaQueryHint</code> (the default) if the DFE engine is only used with queries that have the <code>useDFE</code> query hint set to <code>true</code>.</p>"""
    gremlin: NotRequired[
        "capo_neptunedata.types.query_language_version.QueryLanguageVersion"
    ]
    """<p>Contains information about the Gremlin query language available on your cluster. Specifically, it contains a version field that specifies the current TinkerPop version being used by the engine.</p>"""
    sparql: NotRequired[
        "capo_neptunedata.types.query_language_version.QueryLanguageVersion"
    ]
    """<p>Contains information about the SPARQL query language available on your cluster. Specifically, it contains a version field that specifies the current SPARQL version being used by the engine.</p>"""
    opencypher: NotRequired[
        "capo_neptunedata.types.query_language_version.QueryLanguageVersion"
    ]
    """<p>Contains information about the openCypher query language available on your cluster. Specifically, it contains a version field that specifies the current operCypher version being used by the engine.</p>"""
    lab_mode: NotRequired["capo_neptunedata.types.string_valued_map.StringValuedMap"]
    """<p>Contains Lab Mode settings being used by the engine.</p>"""
    rolling_back_trx_count: NotRequired["int"]
    """<p>If there are transactions being rolled back, this field is set to the number of such transactions. If there are none, the field doesn't appear at all.</p>"""
    rolling_back_trx_earliest_start_time: NotRequired["str"]
    """<p>Set to the start time of the earliest transaction being rolled back. If no transactions are being rolled back, the field doesn't appear at all.</p>"""
    features: NotRequired[
        "capo_neptunedata.types.document_valued_map.DocumentValuedMap"
    ]
    """<p>Contains status information about the features enabled on your DB cluster.</p>"""
    settings: NotRequired["capo_neptunedata.types.string_valued_map.StringValuedMap"]
    """<p>Contains information about the current settings on your DB cluster. For example, contains the current cluster query timeout setting (<code>clusterQueryTimeoutInMs</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEngineStatusOutput:
    out: GetEngineStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("dbEngineVersion") is not None:
        out["db_engine_version"] = data["dbEngineVersion"]
    if data.get("role") is not None:
        out["role"] = data["role"]
    if data.get("dfeQueryEngine") is not None:
        out["dfe_query_engine"] = data["dfeQueryEngine"]
    if data.get("gremlin") is not None:
        import capo_neptunedata.types.query_language_version

        out["gremlin"] = (
            capo_neptunedata.types.query_language_version._deserialize_json(
                data["gremlin"]
            )
        )
    if data.get("sparql") is not None:
        import capo_neptunedata.types.query_language_version

        out["sparql"] = capo_neptunedata.types.query_language_version._deserialize_json(
            data["sparql"]
        )
    if data.get("opencypher") is not None:
        import capo_neptunedata.types.query_language_version

        out["opencypher"] = (
            capo_neptunedata.types.query_language_version._deserialize_json(
                data["opencypher"]
            )
        )
    if data.get("labMode") is not None:
        import capo_neptunedata.types.string_valued_map

        out["lab_mode"] = capo_neptunedata.types.string_valued_map._deserialize_json(
            data["labMode"]
        )
    if data.get("rollingBackTrxCount") is not None:
        out["rolling_back_trx_count"] = data["rollingBackTrxCount"]
    if data.get("rollingBackTrxEarliestStartTime") is not None:
        out["rolling_back_trx_earliest_start_time"] = data[
            "rollingBackTrxEarliestStartTime"
        ]
    if data.get("features") is not None:
        import capo_neptunedata.types.document_valued_map

        out["features"] = capo_neptunedata.types.document_valued_map._deserialize_json(
            data["features"]
        )
    if data.get("settings") is not None:
        import capo_neptunedata.types.string_valued_map

        out["settings"] = capo_neptunedata.types.string_valued_map._deserialize_json(
            data["settings"]
        )
    return out
