"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AutoTuneOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.auto_tune_options
    import capo_elasticsearch_service.types.auto_tune_status


class AutoTuneOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_elasticsearch_service.types.auto_tune_options.AutoTuneOptions"
    ]
    """<p> Specifies Auto-Tune options for the specified Elasticsearch domain.</p>"""
    status: NotRequired[
        "capo_elasticsearch_service.types.auto_tune_status.AutoTuneStatus"
    ]
    """<p> Specifies Status of the Auto-Tune options for the specified Elasticsearch domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoTuneOptionsStatus:
    out: AutoTuneOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.auto_tune_options

        out["options"] = (
            capo_elasticsearch_service.types.auto_tune_options._deserialize_json(
                data["Options"]
            )
        )
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.auto_tune_status

        out["status"] = (
            capo_elasticsearch_service.types.auto_tune_status._deserialize_json(
                data["Status"]
            )
        )
    return out
