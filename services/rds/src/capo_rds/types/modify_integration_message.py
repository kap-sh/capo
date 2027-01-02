"""Generated from Smithy shape ``com.amazonaws.rds#ModifyIntegrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.data_filter
    import capo_rds.types.data_rules
    import capo_rds.types.integration_description
    import capo_rds.types.integration_identifier
    import capo_rds.types.integration_name


class ModifyIntegrationMessage(TypedDict, closed=True):
    integration_identifier: NotRequired[
        "capo_rds.types.integration_identifier.IntegrationIdentifier"
    ]
    """<p>The unique identifier of the integration to modify.</p>"""
    integration_name: NotRequired["capo_rds.types.integration_name.IntegrationName"]
    """<p>A new name for the integration.</p>"""
    data_filter: NotRequired["capo_rds.types.data_filter.DataFilter"]
    """<p>A new data filter for the integration. For more information, see <a href="https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_Zero_ETL_Filtering.html">Data filtering for Aurora zero-ETL integrations with Amazon Redshift</a> or <a href="https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/zero-etl.filtering.html">Data filtering for Amazon RDS zero-ETL integrations with Amazon Redshift</a>.</p>"""
    description: NotRequired[
        "capo_rds.types.integration_description.IntegrationDescription"
    ]
    """<p>A new description for the integration.</p>"""
    data_rules: NotRequired["capo_rds.types.data_rules.DataRules"]
    """<p>New data rules for the integration, provided as a JSON string. Data rules define how data is processed for the integration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyIntegrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "integration_identifier" in value:
        pairs.append(
            (f"{key_prefix}IntegrationIdentifier", str(value["integration_identifier"]))
        )
    if "integration_name" in value:
        pairs.append((f"{key_prefix}IntegrationName", str(value["integration_name"])))
    if "data_filter" in value:
        pairs.append((f"{key_prefix}DataFilter", str(value["data_filter"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "data_rules" in value:
        pairs.append((f"{key_prefix}DataRules", str(value["data_rules"])))
