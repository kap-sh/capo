"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.change_set_state
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.core_network_policy_alias
    import capo_networkmanager.types.core_network_policy_error_list
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.dry_run_state
    import capo_networkmanager.types.integer
    import capo_networkmanager.types.server_side_string
    import capo_networkmanager.types.synthesized_json_core_network_policy_document


class CoreNetworkPolicy(TypedDict, closed=True):
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of a core network.</p>"""
    policy_version_id: NotRequired["capo_networkmanager.types.integer.Integer"]
    """<p>The ID of the policy version.</p>"""
    alias: NotRequired[
        "capo_networkmanager.types.core_network_policy_alias.CoreNetworkPolicyAlias"
    ]
    """<p>Whether a core network policy is the current LIVE policy or the most recently submitted policy.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of a core network policy.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when a core network policy was created.</p>"""
    change_set_state: NotRequired[
        "capo_networkmanager.types.change_set_state.ChangeSetState"
    ]
    """<p>The state of a core network policy.</p>"""
    policy_errors: NotRequired[
        "capo_networkmanager.types.core_network_policy_error_list.CoreNetworkPolicyErrorList"
    ]
    """<p>Describes any errors in a core network policy.</p>"""
    policy_document: NotRequired[
        "capo_networkmanager.types.synthesized_json_core_network_policy_document.SynthesizedJsonCoreNetworkPolicyDocument"
    ]
    """<p>Describes a core network policy.</p>"""
    dry_run_state: NotRequired["capo_networkmanager.types.dry_run_state.DryRunState"]
    """<p>The state of the dry run for the policy version.</p> <p>Possible values:</p> <p> <code>PENDING</code> - The dry run is in progress.</p> <p> <code>AVAILABLE</code> - The dry run results are ready.</p> <p> <code>STALE</code> - The dry run no longer reflects the current state of the core network. To get current results, start a new dry run.</p> <p> <code>FAILED</code> - The dry run failed. For the reason, see <code>DryRunFailureReason</code>.</p>"""
    dry_run_updated_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when the dry run state of the policy version was last updated.</p>"""
    dry_run_failure_reason: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The reason that the dry run failed. The service returns this value only when <code>DryRunState</code> is <code>FAILED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CoreNetworkPolicy) -> dict:
    out: dict = {}
    if "core_network_id" in value:
        out["CoreNetworkId"] = value["core_network_id"]
    if "policy_version_id" in value:
        out["PolicyVersionId"] = value["policy_version_id"]
    if "alias" in value:
        import capo_networkmanager.types.core_network_policy_alias

        out["Alias"] = (
            capo_networkmanager.types.core_network_policy_alias.serialize_json(
                value["alias"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "created_at" in value:
        import capo_networkmanager.types.date_time

        out["CreatedAt"] = capo_networkmanager.types.date_time.serialize_json(
            value["created_at"]
        )
    if "change_set_state" in value:
        import capo_networkmanager.types.change_set_state

        out["ChangeSetState"] = (
            capo_networkmanager.types.change_set_state.serialize_json(
                value["change_set_state"]
            )
        )
    if "policy_errors" in value:
        import capo_networkmanager.types.core_network_policy_error_list

        out["PolicyErrors"] = (
            capo_networkmanager.types.core_network_policy_error_list.serialize_json(
                value["policy_errors"]
            )
        )
    if "policy_document" in value:
        out["PolicyDocument"] = value["policy_document"]
    if "dry_run_state" in value:
        import capo_networkmanager.types.dry_run_state

        out["DryRunState"] = capo_networkmanager.types.dry_run_state.serialize_json(
            value["dry_run_state"]
        )
    if "dry_run_updated_at" in value:
        import capo_networkmanager.types.date_time

        out["DryRunUpdatedAt"] = capo_networkmanager.types.date_time.serialize_json(
            value["dry_run_updated_at"]
        )
    if "dry_run_failure_reason" in value:
        out["DryRunFailureReason"] = value["dry_run_failure_reason"]
    return out


def deserialize_json(data: dict) -> CoreNetworkPolicy:
    out: CoreNetworkPolicy = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("PolicyVersionId") is not None:
        out["policy_version_id"] = data["PolicyVersionId"]
    if data.get("Alias") is not None:
        import capo_networkmanager.types.core_network_policy_alias

        out["alias"] = (
            capo_networkmanager.types.core_network_policy_alias.deserialize_json(
                data["Alias"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("ChangeSetState") is not None:
        import capo_networkmanager.types.change_set_state

        out["change_set_state"] = (
            capo_networkmanager.types.change_set_state.deserialize_json(
                data["ChangeSetState"]
            )
        )
    if data.get("PolicyErrors") is not None:
        import capo_networkmanager.types.core_network_policy_error_list

        out["policy_errors"] = (
            capo_networkmanager.types.core_network_policy_error_list.deserialize_json(
                data["PolicyErrors"]
            )
        )
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("DryRunState") is not None:
        import capo_networkmanager.types.dry_run_state

        out["dry_run_state"] = capo_networkmanager.types.dry_run_state.deserialize_json(
            data["DryRunState"]
        )
    if data.get("DryRunUpdatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["dry_run_updated_at"] = (
            capo_networkmanager.types.date_time.deserialize_json(
                data["DryRunUpdatedAt"]
            )
        )
    if data.get("DryRunFailureReason") is not None:
        out["dry_run_failure_reason"] = data["DryRunFailureReason"]
    return out
