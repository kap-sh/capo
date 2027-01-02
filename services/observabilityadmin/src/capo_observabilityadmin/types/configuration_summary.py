"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.data_sources
    import capo_observabilityadmin.types.processors
    import capo_observabilityadmin.types.sinks
    import capo_observabilityadmin.types.sources


class ConfigurationSummary(TypedDict, closed=True):
    sources: NotRequired["capo_observabilityadmin.types.sources.Sources"]
    """<p>The list of data sources configured in the pipeline.</p>"""
    data_sources: NotRequired["capo_observabilityadmin.types.data_sources.DataSources"]
    """<p>The list of data sources that provide telemetry data to the pipeline.</p>"""
    processors: NotRequired["capo_observabilityadmin.types.processors.Processors"]
    """<p>The list of processors configured in the pipeline for data transformation.</p>"""
    processor_count: NotRequired["int"]
    """<p>The total number of processors configured in the pipeline.</p>"""
    sinks: NotRequired["capo_observabilityadmin.types.sinks.Sinks"]
    """<p>The list of destinations where processed data is sent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationSummary:
    out: ConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Sources") is not None:
        import capo_observabilityadmin.types.sources

        out["sources"] = capo_observabilityadmin.types.sources._deserialize_json(
            data["Sources"]
        )
    if data.get("DataSources") is not None:
        import capo_observabilityadmin.types.data_sources

        out["data_sources"] = (
            capo_observabilityadmin.types.data_sources._deserialize_json(
                data["DataSources"]
            )
        )
    if data.get("Processors") is not None:
        import capo_observabilityadmin.types.processors

        out["processors"] = capo_observabilityadmin.types.processors._deserialize_json(
            data["Processors"]
        )
    if data.get("ProcessorCount") is not None:
        out["processor_count"] = data["ProcessorCount"]
    if data.get("Sinks") is not None:
        import capo_observabilityadmin.types.sinks

        out["sinks"] = capo_observabilityadmin.types.sinks._deserialize_json(
            data["Sinks"]
        )
    return out
