"""Generated from Smithy shape ``com.amazonaws.athena#ManagedQueryResultsConfigurationUpdates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.boxed_boolean
    import capo_athena.types.managed_query_results_encryption_configuration


class ManagedQueryResultsConfigurationUpdates(TypedDict, closed=True):
    enabled: NotRequired["capo_athena.types.boxed_boolean.BoxedBoolean"]
    """<p>If set to true, specifies that Athena manages query results in Athena owned storage.</p>"""
    encryption_configuration: NotRequired[
        "capo_athena.types.managed_query_results_encryption_configuration.ManagedQueryResultsEncryptionConfiguration"
    ]
    """<p>If you encrypt query and calculation results in Athena owned storage, this field indicates the encryption option (for example, SSE_KMS or CSE_KMS) and key information.</p>"""
    remove_encryption_configuration: NotRequired[
        "capo_athena.types.boxed_boolean.BoxedBoolean"
    ]
    """<p>If set to true, it removes workgroup from Athena owned storage. The existing query results are cleaned up after 24hrs. You must provide query results in location specified under <code>ResultConfiguration$OutputLocation</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ManagedQueryResultsConfigurationUpdates) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "encryption_configuration" in value:
        import capo_athena.types.managed_query_results_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_athena.types.managed_query_results_encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "remove_encryption_configuration" in value:
        out["RemoveEncryptionConfiguration"] = value["remove_encryption_configuration"]
    return out
