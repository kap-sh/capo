"""Generated from Smithy shape ``com.amazonaws.rds#StartActivityStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.activity_stream_mode
    import capo_rds.types.boolean_optional
    import capo_rds.types.string


class StartActivityStreamRequest(TypedDict, closed=True):
    resource_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the DB cluster, for example, <code>arn:aws:rds:us-east-1:12345667890:cluster:das-cluster</code>.</p>"""
    mode: NotRequired["capo_rds.types.activity_stream_mode.ActivityStreamMode"]
    """<p>Specifies the mode of the database activity stream. Database events such as a change or access generate an activity stream event. The database session can handle these events either synchronously or asynchronously.</p>"""
    kms_key_id: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Web Services KMS key identifier for encrypting messages in the database activity stream. The Amazon Web Services KMS key identifier is the key ARN, key ID, alias ARN, or alias name for the KMS key.</p>"""
    apply_immediately: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether or not the database activity stream is to start as soon as possible, regardless of the maintenance window for the database.</p>"""
    engine_native_audit_fields_included: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether the database activity stream includes engine-native audit fields. This option applies to an Oracle or Microsoft SQL Server DB instance. By default, no engine-native audit fields are included.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: StartActivityStreamRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
    if "mode" in value:
        import capo_rds.types.activity_stream_mode

        capo_rds.types.activity_stream_mode._serialize_query(
            value["mode"], pairs, f"{key_prefix}Mode"
        )
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "apply_immediately" in value:
        pairs.append(
            (
                f"{key_prefix}ApplyImmediately",
                "true" if value["apply_immediately"] else "false",
            )
        )
    if "engine_native_audit_fields_included" in value:
        pairs.append(
            (
                f"{key_prefix}EngineNativeAuditFieldsIncluded",
                "true" if value["engine_native_audit_fields_included"] else "false",
            )
        )
