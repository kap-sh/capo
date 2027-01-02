"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyIntegrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.integration_arn
    import capo_redshift.types.integration_description
    import capo_redshift.types.integration_name


class ModifyIntegrationMessage(TypedDict, closed=True):
    integration_arn: NotRequired["capo_redshift.types.integration_arn.IntegrationArn"]
    """<p>The unique identifier of the integration to modify.</p>"""
    description: NotRequired[
        "capo_redshift.types.integration_description.IntegrationDescription"
    ]
    """<p>A new description for the integration.</p>"""
    integration_name: NotRequired[
        "capo_redshift.types.integration_name.IntegrationName"
    ]
    """<p>A new name for the integration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyIntegrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "integration_arn" in value:
        pairs.append((f"{key_prefix}IntegrationArn", str(value["integration_arn"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "integration_name" in value:
        pairs.append((f"{key_prefix}IntegrationName", str(value["integration_name"])))
