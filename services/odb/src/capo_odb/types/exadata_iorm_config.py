"""Generated from Smithy shape ``com.amazonaws.odb#ExadataIormConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.db_iorm_config_list
    import capo_odb.types.iorm_lifecycle_state
    import capo_odb.types.objective


class ExadataIormConfig(TypedDict, closed=True):
    db_plans: NotRequired["capo_odb.types.db_iorm_config_list.DbIormConfigList"]
    """<p>An array of IORM settings for all the database in the Exadata DB system.</p>"""
    lifecycle_details: NotRequired["str"]
    """<p>Additional information about the current lifecycleState.</p>"""
    lifecycle_state: NotRequired[
        "capo_odb.types.iorm_lifecycle_state.IormLifecycleState"
    ]
    """<p>The current state of IORM configuration for the Exadata DB system.</p>"""
    objective: NotRequired["capo_odb.types.objective.Objective"]
    """<p>The current value for the IORM objective. The default is AUTO.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExadataIormConfig:
    out: ExadataIormConfig = {}  # type: ignore[typeddict-item]
    if data.get("dbPlans") is not None:
        import capo_odb.types.db_iorm_config_list

        out["db_plans"] = capo_odb.types.db_iorm_config_list._deserialize_aws_json_1_0(
            data["dbPlans"]
        )
    if data.get("lifecycleDetails") is not None:
        out["lifecycle_details"] = data["lifecycleDetails"]
    if data.get("lifecycleState") is not None:
        import capo_odb.types.iorm_lifecycle_state

        out["lifecycle_state"] = (
            capo_odb.types.iorm_lifecycle_state._deserialize_aws_json_1_0(
                data["lifecycleState"]
            )
        )
    if data.get("objective") is not None:
        import capo_odb.types.objective

        out["objective"] = capo_odb.types.objective._deserialize_aws_json_1_0(
            data["objective"]
        )
    return out
