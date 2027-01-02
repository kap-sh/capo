"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#SourceLogsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.centralize_with_data_protection
    import capo_observabilityadmin.types.data_source_filter_string
    import capo_observabilityadmin.types.encrypted_log_group_strategy
    import capo_observabilityadmin.types.logs_filter_string


class SourceLogsConfiguration(TypedDict, closed=True):
    log_group_selection_criteria: (
        "capo_observabilityadmin.types.logs_filter_string.LogsFilterString"
    )
    """<p>The selection criteria that specifies which source log groups to centralize. The selection criteria uses the same format as OAM link filters.</p>"""
    data_source_selection_criteria: NotRequired[
        "capo_observabilityadmin.types.data_source_filter_string.DataSourceFilterString"
    ]
    """<p>The selection criteria that specifies which data sources to centralize. The selection criteria uses the same filter expression format as <code>LogGroupSelectionCriteria</code>, but operates on <code>DataSourceName</code> and <code>DataSourceType</code> operands. When both <code>LogGroupSelectionCriteria</code> and <code>DataSourceSelectionCriteria</code> are specified, a log event must match both criteria to be centralized.</p>"""
    encrypted_log_group_strategy: "capo_observabilityadmin.types.encrypted_log_group_strategy.EncryptedLogGroupStrategy"
    """<p>A strategy determining whether to centralize source log groups that are encrypted with customer managed KMS keys (CMK). ALLOW will consider CMK encrypted source log groups for centralization while SKIP will skip CMK encrypted source log groups from centralization.</p>"""
    centralize_with_data_protection: NotRequired[
        "capo_observabilityadmin.types.centralize_with_data_protection.CentralizeWithDataProtection"
    ]
    """<p>Specifies whether this centralization rule centralizes log events with data protection applied. If you don't specify this setting, or you set it to <code>DISABLED</code>, the rule centralizes the original log events, including any sensitive data that a data protection policy on the source log group masks.</p> <p>When you set this to <code>ENABLED</code>, the rule centralizes the same masked data that anyone in the source account without the <code>logs:Unmask</code> permission sees. The rule doesn't copy the original values to the destination, so you can't unmask them in the destination account. The rule centralizes log events from source log groups that don't have a data protection policy without changes.</p> <p>The setting applies only to log events that the rule centralizes after you enable it. It doesn't change log events that the rule already centralized.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceLogsConfiguration) -> dict:
    out: dict = {}
    out["LogGroupSelectionCriteria"] = value.get("log_group_selection_criteria", "*")
    if "data_source_selection_criteria" in value:
        out["DataSourceSelectionCriteria"] = value["data_source_selection_criteria"]
    import capo_observabilityadmin.types.encrypted_log_group_strategy

    out["EncryptedLogGroupStrategy"] = (
        capo_observabilityadmin.types.encrypted_log_group_strategy._serialize_json(
            value["encrypted_log_group_strategy"]
        )
    )
    if "centralize_with_data_protection" in value:
        import capo_observabilityadmin.types.centralize_with_data_protection

        out["CentralizeWithDataProtection"] = (
            capo_observabilityadmin.types.centralize_with_data_protection._serialize_json(
                value["centralize_with_data_protection"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SourceLogsConfiguration:
    out: SourceLogsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("LogGroupSelectionCriteria") is not None:
        out["log_group_selection_criteria"] = data["LogGroupSelectionCriteria"]
    else:
        out["log_group_selection_criteria"] = "*"
    if data.get("DataSourceSelectionCriteria") is not None:
        out["data_source_selection_criteria"] = data["DataSourceSelectionCriteria"]
    if data.get("EncryptedLogGroupStrategy") is not None:
        import capo_observabilityadmin.types.encrypted_log_group_strategy

        out["encrypted_log_group_strategy"] = (
            capo_observabilityadmin.types.encrypted_log_group_strategy._deserialize_json(
                data["EncryptedLogGroupStrategy"]
            )
        )
    else:
        import typing

        out["encrypted_log_group_strategy"] = typing.cast(
            "capo_observabilityadmin.types.encrypted_log_group_strategy.EncryptedLogGroupStrategy",
            "",
        )
    if data.get("CentralizeWithDataProtection") is not None:
        import capo_observabilityadmin.types.centralize_with_data_protection

        out["centralize_with_data_protection"] = (
            capo_observabilityadmin.types.centralize_with_data_protection._deserialize_json(
                data["CentralizeWithDataProtection"]
            )
        )
    return out
