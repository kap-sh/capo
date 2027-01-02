"""Generated from Smithy shape ``com.amazonaws.emr#CreatePersistentAppUIOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.xml_string_max_len256


class CreatePersistentAppUIOutput(TypedDict, closed=True):
    persistent_app_ui_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The persistent application user interface identifier.</p>"""
    runtime_role_enabled_cluster: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>Represents if the EMR on EC2 cluster that the persisent application user interface is created for is a runtime role enabled cluster or not.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePersistentAppUIOutput:
    out: CreatePersistentAppUIOutput = {}  # type: ignore[typeddict-item]
    if data.get("PersistentAppUIId") is not None:
        out["persistent_app_ui_id"] = data["PersistentAppUIId"]
    if data.get("RuntimeRoleEnabledCluster") is not None:
        out["runtime_role_enabled_cluster"] = data["RuntimeRoleEnabledCluster"]
    return out
