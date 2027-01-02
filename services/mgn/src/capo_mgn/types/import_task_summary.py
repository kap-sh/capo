"""Generated from Smithy shape ``com.amazonaws.mgn#ImportTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_task_summary_applications
    import capo_mgn.types.import_task_summary_servers
    import capo_mgn.types.import_task_summary_waves


class ImportTaskSummary(TypedDict, closed=True):
    waves: NotRequired[
        "capo_mgn.types.import_task_summary_waves.ImportTaskSummaryWaves"
    ]
    """<p>Import task summary waves.</p>"""
    applications: NotRequired[
        "capo_mgn.types.import_task_summary_applications.ImportTaskSummaryApplications"
    ]
    """<p>Import task summary applications.</p>"""
    servers: NotRequired[
        "capo_mgn.types.import_task_summary_servers.ImportTaskSummaryServers"
    ]
    """<p>Import task summary servers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportTaskSummary:
    out: ImportTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("waves") is not None:
        import capo_mgn.types.import_task_summary_waves

        out["waves"] = capo_mgn.types.import_task_summary_waves._deserialize_json(
            data["waves"]
        )
    if data.get("applications") is not None:
        import capo_mgn.types.import_task_summary_applications

        out["applications"] = (
            capo_mgn.types.import_task_summary_applications._deserialize_json(
                data["applications"]
            )
        )
    if data.get("servers") is not None:
        import capo_mgn.types.import_task_summary_servers

        out["servers"] = capo_mgn.types.import_task_summary_servers._deserialize_json(
            data["servers"]
        )
    return out
