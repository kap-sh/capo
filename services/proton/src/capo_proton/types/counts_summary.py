"""Generated from Smithy shape ``com.amazonaws.proton#CountsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_counts_summary


class CountsSummary(TypedDict, closed=True):
    components: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The total number of components in the Amazon Web Services account.</p> <p>The semantics of the <code>components</code> field are different from the semantics of results for other infrastructure-provisioning resources. That's because at this time components don't have associated templates, therefore they don't have the concept of staleness. The <code>components</code> object will only contain <code>total</code> and <code>failed</code> members.</p>"""
    environments: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The staleness counts for Proton environments in the Amazon Web Services account. The <code>environments</code> object will only contain <code>total</code> members.</p>"""
    environment_templates: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The total number of environment templates in the Amazon Web Services account. The <code>environmentTemplates</code> object will only contain <code>total</code> members.</p>"""
    service_instances: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The staleness counts for Proton service instances in the Amazon Web Services account.</p>"""
    services: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The staleness counts for Proton services in the Amazon Web Services account.</p>"""
    service_templates: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The total number of service templates in the Amazon Web Services account. The <code>serviceTemplates</code> object will only contain <code>total</code> members.</p>"""
    pipelines: NotRequired[
        "capo_proton.types.resource_counts_summary.ResourceCountsSummary"
    ]
    """<p>The staleness counts for Proton pipelines in the Amazon Web Services account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CountsSummary:
    out: CountsSummary = {}  # type: ignore[typeddict-item]
    if data.get("components") is not None:
        import capo_proton.types.resource_counts_summary

        out["components"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["components"]
            )
        )
    if data.get("environments") is not None:
        import capo_proton.types.resource_counts_summary

        out["environments"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["environments"]
            )
        )
    if data.get("environmentTemplates") is not None:
        import capo_proton.types.resource_counts_summary

        out["environment_templates"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["environmentTemplates"]
            )
        )
    if data.get("serviceInstances") is not None:
        import capo_proton.types.resource_counts_summary

        out["service_instances"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["serviceInstances"]
            )
        )
    if data.get("services") is not None:
        import capo_proton.types.resource_counts_summary

        out["services"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["services"]
            )
        )
    if data.get("serviceTemplates") is not None:
        import capo_proton.types.resource_counts_summary

        out["service_templates"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["serviceTemplates"]
            )
        )
    if data.get("pipelines") is not None:
        import capo_proton.types.resource_counts_summary

        out["pipelines"] = (
            capo_proton.types.resource_counts_summary._deserialize_aws_json_1_0(
                data["pipelines"]
            )
        )
    return out
